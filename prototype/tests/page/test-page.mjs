// Test de la page dans Chrome sans interface, par le protocole DevTools.
// Lancé par scripts/test-page.sh (serveur sur 127.0.0.1:8100, Gemma chargé).
// node --experimental-websocket tests/page/test-page.mjs <port-devtools> <dossier-captures>
import fs from "node:fs";

const port = process.argv[2], sortie = process.argv[3];
const suffixe = process.argv[4] || "";   // ex. « ?presentation=1 » (mode présentation)
const prefixe = suffixe ? "presentation-" : "";
const attendre = ms => new Promise(r => setTimeout(r, ms));
const cibles = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
const page = cibles.find(c => c.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener("open", r));
let id = 0; const enAttente = new Map(); const erreurs = [];
ws.addEventListener("message", ev => {
  const m = JSON.parse(ev.data);
  if (m.id && enAttente.has(m.id)) { enAttente.get(m.id)(m); enAttente.delete(m.id); }
  if (m.method === "Runtime.exceptionThrown") erreurs.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
  if (m.method === "Log.entryAdded" && m.params.entry.level === "error") erreurs.push(m.params.entry.text + " " + (m.params.entry.url || ""));
});
const cdp = (method, params = {}) => new Promise(r => { const i = ++id; enAttente.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => (await cdp("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true })).result.result.value;
const capture = async nom => { const r = await cdp("Page.captureScreenshot", { format: "png" }); fs.writeFileSync(`${sortie}/${prefixe}${nom}.png`, Buffer.from(r.result.data, "base64")); };

await cdp("Runtime.enable"); await cdp("Log.enable"); await cdp("Page.enable");
await cdp("Emulation.setDeviceMetricsOverride", { width: 1500, height: 950, deviceScaleFactor: 1, mobile: false });
await cdp("Page.navigate", { url: "http://127.0.0.1:8100/" + suffixe });
await attendre(6000);
const res = {};
res.resume = await ev(`document.getElementById("resume").textContent`);
res.etat = await ev(`document.getElementById("etat-texte").textContent`);
res.noeudsCanvas = await ev(`!!document.querySelector("#reseau canvas")`);
res.articles = await ev(`document.getElementById("ar-choix").options.length - 1`);
await capture("1-accueil");

// Fiche
await ev(`(() => { const c = document.getElementById("recherche"); c.value = "ACP"; c.dispatchEvent(new KeyboardEvent("keydown", {key: "Enter"})); })()`);
await attendre(2500);
res.fiche = await ev(`document.getElementById("p-fiche").querySelector("h2")?.textContent`);
res.ficheSections = await ev(`[...document.querySelectorAll("#p-fiche h3")].map(h => h.textContent)`);
res.fichePages = await ev(`document.querySelectorAll("#p-fiche .pages a").length`);
res.premierLienPage = await ev(`document.querySelector("#p-fiche .pages a")?.getAttribute("href")`);
await capture("2-fiche");

// Question
await ev(`document.querySelector('[data-onglet="question"]').click()`);
await ev(`document.getElementById("q-texte").value = "Pourquoi l'ACP diagonalise-t-elle la matrice de variance-covariance ?"`);
await ev(`document.getElementById("f-question").requestSubmit()`);
// Pendant la réflexion, seulement « Réflexion en cours… N s » (relevé toutes les 250 ms).
const vus = new Set();
for (let i = 0; i < 240; i++) {
  await attendre(250);
  const e = await ev(`document.getElementById("q-etapes").textContent`);
  if (e) vus.add(e.replace(/\d+ s$/, "N s"));
  if (await ev(`document.querySelector("#q-reponse .temps")?.textContent`)) break;
}
res.etapesVues = [...vus];
res.modeleChoisi = await ev(`document.getElementById("q-modele").value`);
res.temps = await ev(`document.querySelector("#q-reponse .temps")?.textContent`);
res.citesCliquables = await ev(`[...document.querySelectorAll("#q-reponse a.cite")].map(a => a.textContent + " " + a.getAttribute("href")).slice(0, 4)`);
res.sources = await ev(`document.querySelectorAll("#q-reponse .citations li").length`);
res.katex = await ev(`document.querySelectorAll("#q-reponse .katex").length`);
res.allumes = await ev(`document.getElementById("eteindre").hidden === false`);
res.debutReponse = await ev(`document.querySelector("#q-reponse .reponse")?.textContent.slice(0, 160)`);
await capture("3-question");
await ev(`document.querySelector("#q-reponse .citations")?.scrollIntoView()`);
await attendre(300);
await capture("3b-sources");

// Parcours
await ev(`document.querySelector('[data-onglet="parcours"]').click()`);
await ev(`document.getElementById("pc-concept").value = "AFC"`);
await ev(`document.getElementById("f-parcours").requestSubmit()`);
await attendre(2500);
res.parcours = await ev(`[...document.querySelectorAll("#pc-resultat .groupe-annee h3")].map(h => h.textContent)`);
res.parcoursEtapes = await ev(`document.querySelectorAll("#pc-resultat ol.etapes > li").length`);
await capture("4-parcours");

// Article
await ev(`(() => { const s = document.getElementById("ar-choix"); s.selectedIndex = 1; s.dispatchEvent(new Event("change")); })()`);
await attendre(2500);
res.article = await ev(`document.querySelector("#ar-resultat h2")?.textContent`);
res.articleSections = await ev(`[...document.querySelectorAll("#ar-resultat h3")].map(h => h.textContent)`);
await capture("5-article");

// Injection : une réponse avec du HTML ne doit jamais s'exécuter
res.xss = await ev(`(() => { window.__x = 0; const d = document.createElement("div"); document.body.appendChild(d);
  StudioTest.rendreMarkdown(d, "<img src=x onerror='window.__x=1'> <script>window.__x=2<\\/script> [1] et [9] $x^2$ [lien](javascript:window.__x=3) <iframe src='/'></iframe>",
    [{n: 1, url: "/docs/document:x#page=3", libelle: "L", page: 3}]);
  return new Promise(r => setTimeout(() => r({ x: window.__x, html: d.innerHTML.slice(0, 50), img: d.querySelectorAll("img").length,
    script: d.querySelectorAll("script, iframe").length, jsHref: [...d.querySelectorAll("a")].filter(a => (a.getAttribute("href") || "").startsWith("javascript")).length,
    cite: d.querySelectorAll("a.cite").length, katex: d.querySelectorAll(".katex").length, texte9: d.textContent.includes("[9]") }), 400)); })()`);
res.erreurs = erreurs;
console.log(JSON.stringify(res, null, 1));
ws.close();
