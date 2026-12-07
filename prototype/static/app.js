/* ESSAI Research Studio : page unique, sans framework.
   Base : l'explorateur de tools/apercu_graphe.py du kit, avec les données lues dans l'API.
   Tout texte venu du serveur (libellés, passages extraits des PDF) est inséré avec
   textContent ; seule la réponse du modèle passe par marked, puis DOMPurify. */
(function () {
  "use strict";
  // Mode présentation (?presentation=1) : classe sur <body>, le reste dans presentation.css.
  const PRESENTATION = new URLSearchParams(location.search).get("presentation") === "1";
  if (PRESENTATION) document.body.classList.add("presentation");

  const COULEURS = { 1: "#257de0", 2: "#f47230", 3: "#00b894" };
  const NEUTRE = "#9c9c9c";
  const SURBRILLANCE = "#ffd23f";
  const VERBES = {
    part_of: "fait partie de", taught_in: "enseigné dans", prerequisite_of: "prérequis de",
    uses: "utilise", extends: "généralise", is_a: "est une sorte de",
    evaluated_by: "évalué par", implemented_by: "mis en œuvre par", covers: "traite",
    recommends: "recommande", related_to: "lié à"
  };
  const TYPES = { concept: "Concept", chapter: "Chapitre", subject: "Matière", tool: "Outil", document: "Document" };
  const GENRES = { notion: "notion", method: "méthode", algorithm: "algorithme", metric: "mesure",
                   result: "résultat", course: "cours", exercises: "TD ou TP", article: "article", book: "livre" };
  const ROLES = { definition: "définition", example: "exemple", exercise: "exercice",
                  application: "application", deepening: "approfondissement", taught_in: "chapitre du cours" };
  const ORIGINES = { syllabus: "fiche", document: "document", inference: "inférence" };
  const ORDRE = ["subject:analyse-donnees", "subject:data-mining", "subject:ml-dl", "subject:ai-nlp", "subject:llm"];

  // ------------------------------------------------------------------ outils
  function el(tag, texte, classe) {
    const x = document.createElement(tag);
    if (texte !== undefined && texte !== null) x.textContent = texte;
    if (classe) x.className = classe;
    return x;
  }
  async function api(url, options) {
    const r = await fetch(url, options);
    if (!r.ok) throw new Error(`${r.status} ${(await r.text()).slice(0, 200)}`);
    return r.json();
  }
  function lienPage(libelle, url, texte) {
    const a = el("a", texte || libelle, "page");
    a.href = url; a.target = "_blank"; a.rel = "noopener";
    return a;
  }
  function badgeAnnee(annee) {
    return annee ? el("span", `${annee}A`, `badge an${annee}`) : el("span", "hors cours", "badge");
  }

  // ------------------------------------------------------------------ onglets
  const onglets = document.querySelectorAll(".onglets button");
  function montrer(nom) {
    onglets.forEach(b => b.setAttribute("aria-selected", String(b.dataset.onglet === nom)));
    document.querySelectorAll(".panneau").forEach(p => { p.hidden = p.id !== "p-" + nom; });
  }
  onglets.forEach(b => b.addEventListener("click", () => montrer(b.dataset.onglet)));

  // ------------------------------------------------------------------ état du serveur
  const voyant = document.getElementById("voyant"), etatTexte = document.getElementById("etat-texte");
  // Modèle de réponse : liste et défaut donnés par /api/sante (config.MODELE_CHAT).
  const choixModele = document.getElementById("q-modele");
  const libelleModele = id => (Array.from(choixModele.options).find(o => o.value === id) || {}).textContent || id;
  let chargement = null;
  async function sante() {
    try {
      const s = await api("/api/sante");
      if (!choixModele.options.length) {
        for (const m of s.ollama.modeles) {
          const o = el("option", m.libelle); o.value = m.id;
          choixModele.appendChild(o);
        }
        choixModele.value = s.ollama.modele_defaut;
      }
      const choisi = choixModele.value || s.ollama.modele_defaut;
      const pret = s.ollama.joignable && s.ollama.modeles_charges.some(m => (m.nom || "").split(":")[0] === choisi);
      voyant.className = "voyant " + (!s.ollama.joignable ? "ko" : pret ? "ok" : "attente");
      etatTexte.textContent = !s.ollama.joignable ? "Modèle injoignable (réponses enregistrées seulement)"
        : pret ? `${libelleModele(choisi)} prêt · ${s.index.passages.toLocaleString("fr")} passages`
        : chargement === choisi ? `Chargement de ${libelleModele(choisi)}…`
        : `${libelleModele(choisi)} pas encore chargé`;
      document.getElementById("etat").title =
        `Graphe : étape « ${s.graphe.etape} », ${s.graphe.noeuds} nœuds · index : ${s.index.documents} documents · ` +
        `réponses enregistrées : ${s.cache.reponses}`;
    } catch (e) {
      voyant.className = "voyant ko"; etatTexte.textContent = "Serveur injoignable";
    }
  }
  fetch("/api/prechauffer", { method: "POST" }).then(sante, sante);
  sante();
  // Changer de modèle le charge tout de suite (16 à 40 s), pas à la question suivante.
  choixModele.addEventListener("change", () => {
    const m = choixModele.value;
    chargement = m; sante();
    fetch("/api/prechauffer?modele=" + encodeURIComponent(m), { method: "POST" })
      .finally(() => { if (chargement === m) chargement = null; sante(); });
  });
  setInterval(sante, 30000);

  // ------------------------------------------------------------------ graphe
  let DATA, noeuds, reseau, dsNoeuds, vueNoeuds, vueRelations;
  const sortants = new Map(), entrants = new Map(), noeudsPonts = new Set();
  const allumes = new Set();
  const etat = { matieres: new Set(), annees: new Set([1, 2, 3, 0]), groupes: new Set(["concept"]), ponts: false };
  const casesMatieres = new Map(), casesGroupes = new Map(), casesAnnees = new Map();
  const groupe = t => (t === "chapter" || t === "subject") ? "structure" : t;

  function caseACocher(parent, texte, coche, rappel, couleur) {
    const l = document.createElement("label");
    const c = document.createElement("input");
    c.type = "checkbox"; c.checked = coche;
    c.addEventListener("change", () => rappel(c.checked));
    l.appendChild(c);
    if (couleur) { const p = el("span", null, "pastille"); p.style.background = couleur; l.appendChild(p); }
    l.appendChild(document.createTextNode(texte));
    parent.appendChild(l);
    return c;
  }

  function visible(n) {
    if (!n || !etat.groupes.has(groupe(n.type))) return false;
    if (etat.ponts && !noeudsPonts.has(n.id)) return false;
    if (n.type !== "tool" && !etat.annees.has(n.year || 0)) return false;
    if (!n.subjects.length) return true;
    return n.subjects.some(s => etat.matieres.has(s));
  }

  function style(n) {
    const c = n.year ? COULEURS[n.year] : NEUTRE;
    const lumiere = allumes.has(n.id);
    const base = { id: n.id, label: n.label, title: `${TYPES[n.type]} : ${n.label}` };
    if (n.type === "concept") return Object.assign(base, {
      shape: "dot", size: (lumiere ? 14 : 8) + Math.min(16, n.degree * 1.5), borderWidth: lumiere ? 5 : 2,
      shadow: lumiere ? { enabled: true, color: SURBRILLANCE, size: 18, x: 0, y: 0 } : false,
      color: { background: c, border: lumiere ? SURBRILLANCE : "#ffffff",
               highlight: { background: c, border: "#191919" }, hover: { background: c, border: "#191919" } },
      font: { color: "#191919", size: (lumiere ? 16 : 13) + (PRESENTATION ? 5 : 0), bold: lumiere } });
    if (n.type === "subject") return Object.assign(base, {
      shape: "box", margin: 10, color: { background: c, border: c }, font: { color: "#ffffff", size: 16, bold: true } });
    if (n.type === "chapter") return Object.assign(base, {
      shape: "box", margin: 6, borderWidth: 1.5,
      color: { background: "#ffffff", border: c, highlight: { background: "#ffffff", border: "#191919" } },
      font: { color: "#191919", size: 12 } });
    if (n.type === "tool") return Object.assign(base, {
      shape: "diamond", size: 9, color: { background: NEUTRE, border: "#ffffff" }, font: { color: "#666666", size: 12 } });
    const court = n.label.length > 42 ? n.label.slice(0, 40) + "…" : n.label;
    return Object.assign(base, { label: court, shape: "square", size: lumiere ? 12 : 7, borderWidth: lumiere ? 4 : 1,
      color: { background: c, border: lumiere ? SURBRILLANCE : "#ffffff" }, font: { color: "#666666", size: 11 } });
  }
  function styleRelation(e) {
    const titre = `${noeuds.get(e.source).label} → ${VERBES[e.type] || e.type} → ${noeuds.get(e.target).label}\n` +
      `${ORIGINES[e.origin] || e.origin}, confiance ${e.confidence}` + (e.justification ? `\n${e.justification}` : "");
    return { id: e.id, from: e.source, to: e.target, title: titre,
      arrows: { to: { enabled: true, scaleFactor: PRESENTATION ? 0.3 : 0.45 } }, dashes: e.origin === "inference",
      width: PRESENTATION ? (e.bridge ? 1.5 : 0.6) : (e.bridge ? 2.5 : 1),
      color: e.bridge ? { color: PRESENTATION ? "#8a8a8a" : "#191919", highlight: "#191919", hover: "#191919" }
                      : { color: PRESENTATION ? "#e2e2e2" : "#c2c2c2", highlight: "#191919", hover: "#666666" } };
  }

  function rafraichir() {
    vueNoeuds.refresh(); vueRelations.refresh();
    reseau.setOptions({ physics: { enabled: true } });
    reseau.stabilize(250);
  }

  function rendreVisible(ids) {
    let change = false;
    for (const id of ids) {
      const n = noeuds.get(id);
      if (!n || visible(n) || (PRESENTATION && n.type !== "concept")) continue;   // présentation : concepts seuls
      change = true;
      const g = groupe(n.type);
      etat.groupes.add(g); if (casesGroupes.get(g)) casesGroupes.get(g).checked = true;
      n.subjects.forEach(s => { etat.matieres.add(s); const c = casesMatieres.get(s); if (c) c.checked = true; });
      const a = n.year || 0; etat.annees.add(a); if (casesAnnees.get(a)) casesAnnees.get(a).checked = true;
      if (etat.ponts && !noeudsPonts.has(id)) { etat.ponts = false; document.getElementById("ponts").checked = false; }
    }
    if (change) rafraichir();
  }

  function allumer(ids) {
    const avant = [...allumes];
    allumes.clear();
    ids.forEach(i => { if (noeuds.has(i)) allumes.add(i); });
    dsNoeuds.update([...new Set([...avant, ...allumes])].map(i => style(noeuds.get(i))));
    document.getElementById("eteindre").hidden = allumes.size === 0;
    if (!allumes.size) return;
    rendreVisible([...allumes]);
    setTimeout(() => reseau.fit({ nodes: [...allumes], animation: { duration: 500 } }), 350);
  }
  document.getElementById("eteindre").addEventListener("click", () => allumer([]));

  async function initGraphe() {
    DATA = await api("/api/graph");
    noeuds = new Map(DATA.nodes.map(n => [n.id, n]));
    for (const e of DATA.edges) {
      if (!sortants.has(e.source)) sortants.set(e.source, []);
      if (!entrants.has(e.target)) entrants.set(e.target, []);
      sortants.get(e.source).push(e); entrants.get(e.target).push(e);
      if (e.bridge) { noeudsPonts.add(e.source); noeudsPonts.add(e.target); }
    }
    const rang = id => (ORDRE.indexOf(id) + 1) || 99;
    const matieres = DATA.nodes.filter(n => n.type === "subject")
      .sort((a, b) => (a.study_year - b.study_year) || (rang(a.id) - rang(b.id)));
    matieres.forEach(s => etat.matieres.add(s.id));
    const compte = t => DATA.nodes.filter(n => n.type === t).length;
    const m = DATA.meta || {};
    document.getElementById("resume").textContent =
      `${compte("concept")} concepts, ${compte("chapter")} chapitres, ${compte("document")} documents, ` +
      `${compte("tool")} outils, ${DATA.edges.length} relations, ${DATA.edges.filter(e => e.bridge).length} ponts entre matières` +
      ` · graphe « ${m.stage || "?"} »`;

    for (const s of matieres) {
      casesMatieres.set(s.id, caseACocher(document.getElementById("filtre-matieres"), `${s.label} (${s.study_year}A)`, true,
        v => { v ? etat.matieres.add(s.id) : etat.matieres.delete(s.id); rafraichir(); }, COULEURS[s.study_year] || NEUTRE));
    }
    for (const [a, texte] of [[1, "1re"], [2, "2e"], [3, "3e"], [0, "hors cours"]]) {
      casesAnnees.set(a, caseACocher(document.getElementById("filtre-annees"), texte, true,
        v => { v ? etat.annees.add(a) : etat.annees.delete(a); rafraichir(); }, a ? COULEURS[a] : NEUTRE));
    }
    for (const [g, texte] of [["concept", "Concepts"], ["structure", "Chapitres et matières"], ["tool", "Outils"], ["document", "Documents"]]) {
      casesGroupes.set(g, caseACocher(document.getElementById("filtre-types"), texte, etat.groupes.has(g),
        v => { v ? etat.groupes.add(g) : etat.groupes.delete(g); rafraichir(); }));
    }
    document.getElementById("ponts").addEventListener("change", ev => { etat.ponts = ev.target.checked; rafraichir(); });

    dsNoeuds = new vis.DataSet(DATA.nodes.map(style));
    const dsRelations = new vis.DataSet(DATA.edges.map(styleRelation));
    const relParId = new Map(DATA.edges.map(e => [e.id, e]));
    vueNoeuds = new vis.DataView(dsNoeuds, { filter: it => visible(noeuds.get(it.id)) });
    vueRelations = new vis.DataView(dsRelations, { filter: it => {
      const e = relParId.get(it.id);
      if (etat.ponts && !e.bridge) return false;
      return visible(noeuds.get(e.source)) && visible(noeuds.get(e.target));
    } });
    reseau = new vis.Network(document.getElementById("reseau"), { nodes: vueNoeuds, edges: vueRelations },
      { interaction: { hover: true, tooltipDelay: 120 },
        physics: { solver: "forceAtlas2Based",
                   forceAtlas2Based: { gravitationalConstant: -80, springLength: 120, springConstant: 0.05, avoidOverlap: 0.8 },
                   stabilization: { iterations: 400, fit: true } },
        edges: { smooth: { type: "continuous" } },
        layout: { improvedLayout: DATA.nodes.length < 400 } });
    reseau.on("stabilizationIterationsDone", () => reseau.setOptions({ physics: { enabled: false } }));
    reseau.on("click", p => { if (p.nodes.length) ouvrirFiche(p.nodes[0], false); });

    // recherche : concepts, outils et documents, par libellé ou alias
    const liste = document.getElementById("libelles"), listeC = document.getElementById("libelles-concepts");
    for (const n of DATA.nodes) {
      if (!["concept", "tool", "document"].includes(n.type)) continue;
      for (const t of [n.label, ...(n.aliases || [])]) {
        const cle = t.toLowerCase();
        if (parTexte.has(cle)) continue;
        parTexte.set(cle, n.id);
        liste.appendChild(el("option")).value = t;
        if (n.type === "concept") { listeC.appendChild(el("option")).value = t; conceptsParTexte.set(cle, n.id); }
      }
    }
    initArticles();
  }
  const parTexte = new Map(), conceptsParTexte = new Map();
  function trouver(texte, table) {
    const q = texte.trim().toLowerCase();
    if (!q) return null;
    if (table.has(q)) return table.get(q);
    for (const [t, i] of table) if (t.startsWith(q)) return i;
    for (const [t, i] of table) if (t.includes(q)) return i;
    return null;
  }
  const champ = document.getElementById("recherche");
  function chercher() { const id = trouver(champ.value, parTexte); if (id) ouvrirFiche(id, true); }
  champ.addEventListener("change", chercher);
  champ.addEventListener("keydown", ev => { if (ev.key === "Enter") chercher(); });

  // ------------------------------------------------------------------ fiche
  const fiche = document.getElementById("p-fiche");
  function lienNoeud(id, libelle) {
    const b = el("button", libelle || (noeuds.get(id) || {}).label || id, "lien");
    b.type = "button";
    b.addEventListener("click", () => ouvrirFiche(id, true));
    return b;
  }
  function pages(preuves) {
    const s = el("span", null, "pages");
    for (const p of preuves || []) {
      for (const pg of p.pages || []) s.appendChild(lienPage(p.libelle, pg.url, `p. ${pg.n}`));
      if (p.locator) s.appendChild(el("span", p.locator + " ", "muted"));
    }
    return s;
  }
  async function ouvrirFiche(id, centrer) {
    montrer("fiche");
    rendreVisible([id]);
    let d;
    try { d = await api("/api/concept/" + encodeURIComponent(id)); }
    catch (e) { fiche.replaceChildren(el("p", "Fiche introuvable.", "erreur")); return; }
    fiche.replaceChildren();
    fiche.appendChild(el("h2", d.label));
    const infos = [TYPES[d.type]];
    if (d.kind) infos.push(GENRES[d.kind] || d.kind);
    if (d.doc_kind) infos.push(GENRES[d.doc_kind] || d.doc_kind);
    if (d.matieres.length) infos.push(d.matieres.join(", ")); else if (d.type === "concept") infos.push("hors cours");
    const tete = el("div", infos.join(" · "), "muted");
    if (d.type === "concept") tete.appendChild(badgeAnnee(d.year));
    fiche.appendChild(tete);
    if (d.description) fiche.appendChild(el("p", d.description));
    if (d.aliases && d.aliases.length) fiche.appendChild(el("p", "Aussi : " + d.aliases.join(", "), "muted"));
    const actions = el("div", null, "actions");
    if (d.type === "concept") {
      const b = el("button", "Parcours de révision", "bouton"); b.type = "button";
      b.addEventListener("click", () => lancerParcours(d.id)); actions.appendChild(b);
    }
    if (d.type === "document") {
      const p = el("p", [d.title !== d.label ? d.title : null, (d.authors || []).join(", "), d.pub_year].filter(Boolean).join(" · "), "muted");
      fiche.appendChild(p);
      if (!d.scanne) actions.appendChild(lienPage(d.label, d.url, "Ouvrir le document"));
      if (d.pages) actions.appendChild(el("span", `${d.pages} pages` + (d.scanne ? " · scanné, non indexé" : ""), "muted"));
      if (d.article_preparable) {
        const b = el("button", "Préparer la lecture", "bouton"); b.type = "button";
        b.addEventListener("click", () => ouvrirArticle(d.id)); actions.appendChild(b);
      }
    }
    if (actions.childElementCount) fiche.appendChild(actions);
    for (const sec of d.sections) {
      fiche.appendChild(el("h3", `${sec.titre} (${sec.items.length})`));
      const ul = el("ul");
      for (const it of sec.items) {
        const li = el("li");
        li.appendChild(lienNoeud(it.id, it.libelle));
        if (it.type === "concept") li.appendChild(badgeAnnee(it.annee));
        if (it.role) li.appendChild(el("span", " · " + (ROLES[it.role] || it.role), "muted"));
        if (it.pont) li.appendChild(el("span", "pont", "badge pont"));
        if (it.preuves.length) { li.appendChild(el("br")); li.appendChild(pages(it.preuves)); }
        const note = [];
        if (it.justification) note.push(it.justification);
        note.push(`${ORIGINES[it.origine] || it.origine}, confiance ${it.confiance}`);
        li.appendChild(el("span", note.join(" · "), "note"));
        ul.appendChild(li);
      }
      fiche.appendChild(ul);
    }
    fiche.scrollTop = 0;
    reseau.selectNodes(vueNoeuds.get({ filter: it => it.id === id }).length ? [id] : []);
    if (centrer) setTimeout(() => { try { reseau.focus(id, { scale: 1.1, animation: { duration: 400 } }); } catch (e) { /* masqué */ } }, 300);
  }

  // ------------------------------------------------------------------ réponses (markdown + formules + citations)
  function protegerFormules(texte) {
    const formules = [];
    const t = texte.replace(/\$\$([\s\S]+?)\$\$|\\\[([\s\S]+?)\\\]|\\\(([\s\S]+?)\\\)|\$([^$\n]+?)\$/g,
      (m, bloc, bloc2, ligne2, ligne) => {
        formules.push({ tex: bloc || bloc2 || ligne2 || ligne, bloc: Boolean(bloc || bloc2) });
        return `@@F${formules.length - 1}@@`;
      });
    return { t, formules };
  }
  function rendreMarkdown(cible, texte, citations) {
    const { t, formules } = protegerFormules(texte);
    let html = marked.parse(t, { gfm: true, breaks: false });
    html = html.replace(/@@F(\d+)@@/g, (m, i) => {
      const f = formules[Number(i)];
      try { return katex.renderToString(f.tex, { displayMode: f.bloc, throwOnError: false, output: "html", trust: false }); }
      catch (e) { return f.tex.replace(/[<>&]/g, c => ({ "<": "&lt;", ">": "&gt;", "&": "&amp;" }[c])); }
    });
    cible.innerHTML = DOMPurify.sanitize(html, { USE_PROFILES: { html: true, svg: true }, FORBID_TAGS: ["style", "form", "input", "img", "iframe", "object", "embed"] });
    cible.querySelectorAll("a[href]").forEach(a => { a.target = "_blank"; a.rel = "noopener noreferrer"; });
    lierCitations(cible, citations);
  }
  function lierCitations(racine, citations) {
    const parN = new Map((citations || []).map(c => [c.n, c]));
    const marcheur = document.createTreeWalker(racine, NodeFilter.SHOW_TEXT, {
      acceptNode: n => (n.parentElement.closest("code, pre, .katex, a") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT) });
    const textes = [];
    while (marcheur.nextNode()) if (/\[\d{1,2}(\s*[,;]\s*\d{1,2})*\]/.test(marcheur.currentNode.nodeValue)) textes.push(marcheur.currentNode);
    for (const noeud of textes) {
      const frag = document.createDocumentFragment();
      let reste = noeud.nodeValue;
      const re = /\[(\d{1,2}(?:\s*[,;]\s*\d{1,2})*)\]/g;
      let m, dernier = 0;
      while ((m = re.exec(reste))) {
        frag.appendChild(document.createTextNode(reste.slice(dernier, m.index)));
        m[1].split(/\s*[,;]\s*/).forEach(x => {
          const c = parN.get(Number(x));
          if (c) {
            const a = el("a", `[${c.n}]`, "cite"); a.href = c.url; a.target = "_blank"; a.rel = "noopener";
            a.title = `${c.libelle}, p. ${c.page}`; frag.appendChild(a);
          } else frag.appendChild(document.createTextNode(`[${x}]`));
        });
        dernier = re.lastIndex;
      }
      frag.appendChild(document.createTextNode(reste.slice(dernier)));
      noeud.replaceWith(frag);
    }
  }

  // Lecture d'un flux SSE envoyé en réponse à un POST (EventSource ne fait que GET).
  async function poser(question, documentId, zone, etapes, bouton) {
    zone.replaceChildren();
    etapes.textContent = "Recherche…";
    bouton.disabled = true;
    const corps = el("div", null, "reponse");
    const concepts = el("div", null, "concepts-utilises");
    const listeCit = el("div", null, "citations");
    const temps = el("div", null, "temps");
    zone.append(concepts, corps, listeCit, temps);
    let texte = "", citations = [], enAttente = false, minuteur = null;
    const rendre = () => { enAttente = false; rendreMarkdown(corps, texte, citations); };
    // Pendant la réflexion : seulement « Réflexion en cours… » et les secondes écoulées.
    const finReflexion = () => { if (minuteur) { clearInterval(minuteur); minuteur = null; } };
    try {
      const r = await fetch("/api/question", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question, document: documentId || null, modele: choixModele.value || null }) });
      if (!r.ok) throw new Error((await r.json().catch(() => ({}))).detail || r.status);
      const lecteur = r.body.getReader(), dec = new TextDecoder();
      let tampon = "";
      for (;;) {
        const { value, done } = await lecteur.read();
        if (done) break;
        tampon += dec.decode(value, { stream: true });
        let i;
        while ((i = tampon.indexOf("\n\n")) >= 0) {
          const bloc = tampon.slice(0, i); tampon = tampon.slice(i + 2);
          const ev = (bloc.match(/^event: (.*)$/m) || [])[1];
          const data = JSON.parse((bloc.match(/^data: (.*)$/m) || [])[1] || "{}");
          if (ev === "etape") etapes.textContent = data.message;
          else if (ev === "reflexion") {
            const debut = Date.now();
            const afficher = () => { etapes.textContent = `Réflexion en cours… ${Math.round((Date.now() - debut) / 1000)} s`; };
            finReflexion(); afficher(); minuteur = setInterval(afficher, 1000);
          }
          else if (ev === "contexte") {
            // Réponse enregistrée servie après une interruption : elle remplace le début affiché.
            if (data.cache && texte) { texte = ""; corps.replaceChildren(); }
            citations = data.citations;
            afficherContexte(concepts, listeCit, data);
            if (!documentId) allumer(data.concepts.map(c => c.id));
          } else if (ev === "texte") {
            if (minuteur) { finReflexion(); etapes.textContent = ""; }
            texte += data.morceau;
            if (!enAttente) { enAttente = true; requestAnimationFrame(rendre); }
          } else if (ev === "fin") {
            finReflexion(); rendre();
            const t = data.temps;
            temps.textContent = data.cache ? `Réponse enregistrée (${libelleModele(data.modele)} ; le modèle n'a pas répondu à temps).`
              : `${libelleModele(data.modele)} · recherche ${t.recherche} s · ` +
                (t.reflexion != null ? `réflexion dès ${t.reflexion} s · ` : "") +
                `premier mot ${t.premier_mot} s · total ${t.total} s` +
                (t.tokens_prompt ? ` · contexte ${t.tokens_prompt} tokens` : "");
            if (data.cache) corps.prepend(el("span", "réponse enregistrée", "badge cache"));
            etapes.textContent = "";
          } else if (ev === "erreur") {
            finReflexion(); zone.appendChild(el("p", data.message, "erreur")); etapes.textContent = "";
          }
        }
      }
    } catch (e) {
      zone.appendChild(el("p", "Erreur : " + e.message, "erreur")); etapes.textContent = "";
    } finally {
      finReflexion();
      bouton.disabled = false;
    }
  }
  function afficherContexte(zoneConcepts, zoneCit, data) {
    zoneConcepts.replaceChildren(el("span", PRESENTATION ? "Notions mobilisées : " : "Concepts utilisés : ", "muted"));
    data.concepts.forEach((c, i) => {
      if (i) zoneConcepts.appendChild(document.createTextNode(", "));
      const b = lienNoeud(c.id, c.libelle);
      if (c.depart) b.style.fontWeight = "600";
      zoneConcepts.appendChild(b);
    });
    zoneCit.replaceChildren(el("h3", PRESENTATION ? "À relire dans les cours" : "Sources"));
    const ul = el("ul");
    for (const c of data.citations) {
      const li = el("li");
      const det = el("details");
      const sum = el("summary");
      sum.appendChild(el("b", `[${c.n}] `));
      sum.appendChild(document.createTextNode(c.libelle + " · "));
      sum.appendChild(lienPage(c.libelle, c.url, `p. ${c.page}`));
      det.appendChild(sum);
      det.appendChild(el("blockquote", c.extrait));
      li.appendChild(det); ul.appendChild(li);
    }
    zoneCit.appendChild(ul);
  }

  const fQuestion = document.getElementById("f-question");
  fQuestion.addEventListener("submit", ev => {
    ev.preventDefault();
    const q = document.getElementById("q-texte").value.trim();
    if (q.length < 2) return;
    poser(q, null, document.getElementById("q-reponse"), document.getElementById("q-etapes"), fQuestion.querySelector("button"));
  });
  document.querySelectorAll(".p-exemples button").forEach(b => b.addEventListener("click", () => {
    document.getElementById("q-texte").value = b.dataset.question; document.getElementById("q-texte").focus();
  }));
  document.getElementById("q-texte").addEventListener("keydown", ev => {
    if (ev.key === "Enter" && (ev.metaKey || ev.ctrlKey)) fQuestion.requestSubmit();
  });

  // ------------------------------------------------------------------ parcours
  function rendreEtapes(conteneur, groupes, marquerTraites) {
    for (const g of groupes) {
      const bloc = el("div", null, "groupe-annee");
      const h = el("h3", g.titre); h.prepend(badgeAnnee(g.annee)); bloc.appendChild(h);
      const ol = el("ol", null, "etapes");
      for (const e of g.etapes) {
        const li = el("li");
        if (marquerTraites && e.traite_par_article) li.className = "traite";
        li.appendChild(lienNoeud(e.id, e.libelle));
        if (marquerTraites && e.traite_par_article) li.appendChild(el("span", "traité par l'article", "badge"));
        if (e.justification) {
          li.appendChild(el("span", e.justification + (e.vers_libelle ? ` (→ ${e.vers_libelle})` : ""), "note"));
        }
        if (e.page) {
          const s = el("span", "Revoir : ", "note");
          s.appendChild(lienPage(e.page.libelle, e.page.url, `${e.page.libelle}, p. ${e.page.page}`));
          li.appendChild(s);
        } else li.appendChild(el("span", "Pas de page de cours repérée.", "note"));
        ol.appendChild(li);
      }
      bloc.appendChild(ol); conteneur.appendChild(bloc);
    }
  }
  const pcRes = document.getElementById("pc-resultat");
  async function lancerParcours(id) {
    montrer("parcours");
    document.getElementById("pc-concept").value = noeuds.get(id) ? noeuds.get(id).label : id;
    pcRes.replaceChildren(el("p", "Calcul du parcours…", "muted"));
    let p;
    try { p = await api("/api/parcours?concept=" + encodeURIComponent(id)); }
    catch (e) { pcRes.replaceChildren(el("p", "Concept introuvable.", "erreur")); return; }
    pcRes.replaceChildren();
    pcRes.appendChild(el("h2", `Avant « ${p.cible.libelle} »`));
    pcRes.appendChild(el("p", p.etapes.length
      ? `${p.etapes.length} notions à revoir, dans l'ordre, sur ${p.profondeur} niveaux de prérequis au plus.`
      : "Aucun prérequis dans le graphe : ce concept se comprend directement.", "muted"));
    rendreEtapes(pcRes, p.groupes, false);
    const cible = el("div", null, "cible");
    cible.appendChild(el("b", "Objectif : ")); cible.appendChild(lienNoeud(p.cible.id, p.cible.libelle));
    if (p.cible.page) { cible.appendChild(el("br")); cible.appendChild(lienPage(p.cible.page.libelle, p.cible.page.url, `${p.cible.page.libelle}, p. ${p.cible.page.page}`)); }
    pcRes.appendChild(cible);
    allumer([...p.etapes.map(e => e.id), p.cible.id]);
  }
  document.getElementById("f-parcours").addEventListener("submit", ev => {
    ev.preventDefault();
    const id = trouver(document.getElementById("pc-concept").value, conceptsParTexte);
    if (id) lancerParcours(id); else pcRes.replaceChildren(el("p", "Concept introuvable.", "erreur"));
  });

  // ------------------------------------------------------------------ articles
  const arChoix = document.getElementById("ar-choix"), arRes = document.getElementById("ar-resultat");
  async function initArticles() {
    const { articles } = await api("/api/articles");
    if (!articles.length) {
      arRes.replaceChildren(el("p", "Le graphe ne contient encore aucun article relié à des concepts du cours.", "muted"));
      arChoix.disabled = true; return;
    }
    for (const a of articles) {
      const o = el("option", `${a.libelle}${a.annee_publication ? " (" + a.annee_publication + ")" : ""} · ${a.matieres.join(", ")}`);
      o.value = a.id; arChoix.appendChild(o);
    }
    arChoix.addEventListener("change", () => { if (arChoix.value) ouvrirArticle(arChoix.value); });
  }
  async function ouvrirArticle(id) {
    montrer("article");
    arChoix.value = id;
    arRes.replaceChildren(el("p", "Préparation…", "muted"));
    let a;
    try { a = await api("/api/article/" + encodeURIComponent(id)); }
    catch (e) { arRes.replaceChildren(el("p", "Article introuvable.", "erreur")); return; }
    arRes.replaceChildren();
    arRes.appendChild(el("h2", a.titre));
    arRes.appendChild(el("p", [(a.auteurs || []).join(", "), a.annee_publication, a.matieres.join(", "),
      a.pages ? a.pages + " pages" : null].filter(Boolean).join(" · "), "muted"));
    const act = el("div", null, "actions"); act.appendChild(lienPage(a.libelle, a.url, "Ouvrir l'article")); arRes.appendChild(act);

    arRes.appendChild(el("h3", `Concepts du cours qu'il mobilise (${a.concepts_cours.length})`));
    const ul = el("ul");
    for (const c of a.concepts_cours) {
      const li = el("li"); li.appendChild(lienNoeud(c.id, c.libelle)); li.appendChild(badgeAnnee(c.annee));
      if (c.role) li.appendChild(el("span", " · " + (ROLES[c.role] || c.role), "muted"));
      if (c.page_article) { li.appendChild(el("br")); li.appendChild(lienPage(a.libelle, c.url_article, `dans l'article, p. ${c.page_article}`)); }
      ul.appendChild(li);
    }
    if (!a.concepts_cours.length) ul.appendChild(el("li", "Aucun concept du cours relié.", "muted"));
    arRes.appendChild(ul);

    arRes.appendChild(el("h3", `Notions nouvelles, hors cours (${a.notions_nouvelles.length})`));
    const ul2 = el("ul");
    for (const c of a.notions_nouvelles) {
      const li = el("li"); li.appendChild(lienNoeud(c.id, c.libelle));
      if (c.description) li.appendChild(el("span", c.description, "note"));
      if (c.page_article) li.appendChild(lienPage(a.libelle, c.url_article, `dans l'article, p. ${c.page_article}`));
      ul2.appendChild(li);
    }
    if (!a.notions_nouvelles.length) ul2.appendChild(el("li", "Aucune : tout ce qu'il traite est vu en cours.", "muted"));
    arRes.appendChild(ul2);

    arRes.appendChild(el("h3", `Parcours pour le lire (${a.etapes.length} notions)`));
    if (a.etapes.length) rendreEtapes(arRes, a.groupes, true);
    else arRes.appendChild(el("p", "Rien à revoir avant.", "muted"));

    arRes.appendChild(el("h3", "Question sur cet article seulement"));
    const f = el("form", null, "formulaire");
    const ta = el("textarea"); ta.rows = 2; ta.maxLength = 2000; ta.required = true;
    ta.placeholder = "Ex. : Quelle méthode cet article propose-t-il, et sur quelles données ?";
    const ligne = el("div", null, "ligne");
    const b = el("button", "Demander", "bouton principal"); b.type = "submit";
    const et = el("span", null, "muted");
    ligne.append(b, et); f.append(ta, ligne);
    const zone = el("div", null, "reponse-zone");
    f.addEventListener("submit", ev => { ev.preventDefault(); if (ta.value.trim().length >= 2) poser(ta.value.trim(), a.id, zone, et, b); });
    arRes.append(f, zone);
    allumer([...a.concepts_cours.map(c => c.id), ...a.notions_nouvelles.map(c => c.id)]);
    arRes.parentElement.scrollTop = 0;
  }

  // ------------------------------------------------------------------ liste des concepts
  const zoneListe = document.getElementById("liste");
  document.getElementById("voir-liste").addEventListener("click", () => {
    zoneListe.hidden = !zoneListe.hidden;
    if (!zoneListe.hidden && !zoneListe.childElementCount) remplirListe();
    if (!zoneListe.hidden) zoneListe.scrollIntoView({ behavior: "smooth" });
  });
  function remplirListe() {
    const sort = (id, t) => (sortants.get(id) || []).filter(e => e.type === t);
    const entr = (id, t) => (entrants.get(id) || []).filter(e => e.type === t);
    const concepts = DATA.nodes.filter(n => n.type === "concept")
      .sort((a, b) => ((a.year || 9) - (b.year || 9)) || a.label.localeCompare(b.label, "fr"));
    const t = el("table");
    const tete = el("tr");
    ["Concept", "Genre", "Année", "Matières", "À revoir avant", "Documents"].forEach(h => tete.appendChild(el("th", h)));
    t.appendChild(tete);
    for (const n of concepts) {
      const tr = el("tr");
      const td = el("td"); td.appendChild(lienNoeud(n.id)); tr.appendChild(td);
      tr.appendChild(el("td", GENRES[n.kind] || n.kind || ""));
      tr.appendChild(el("td", n.year ? n.year + "A" : "hors cours", "num"));
      tr.appendChild(el("td", n.subjects.map(s => noeuds.get(s).label).join(", ")));
      const avant = entr(n.id, "prerequisite_of").length + sort(n.id, "uses").length + sort(n.id, "extends").length;
      tr.appendChild(el("td", String(avant), "num"));
      tr.appendChild(el("td", String(entr(n.id, "covers").length), "num"));
      t.appendChild(tr);
    }
    zoneListe.appendChild(el("h2", `Concepts (${concepts.length})`));
    zoneListe.appendChild(t);
  }

  // Accès pour les tests d'assainissement (scripts de test de la page), sans effet sur l'appli.
  window.StudioTest = Object.freeze({ rendreMarkdown });

  initGraphe().catch(e => {
    document.getElementById("resume").textContent = "Impossible de charger le graphe : " + e.message;
  });
})();
