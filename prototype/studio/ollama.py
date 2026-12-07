"""Appels à l'API native d'Ollama (127.0.0.1:11434).

Modèles de réponse : config.MODELES_CHAT (gpt-oss-32k par défaut, gemma4-16k au choix).
Vecteurs : bge-m3 (GPU) pour l'indexation, bge-m3-cpu pour les questions. On n'envoie jamais
de num_ctx : un num_ctx différent de celui de la variante ferait recharger le modèle.
Réflexion : réglée par modèle (think) ; son texte (message.thinking) est ignoré.
"""
import json

import httpx
import numpy as np

from . import config

REFLEXION = object()    # signal « le modèle réfléchit » (sans le texte de la réflexion)


def _normaliser(embeddings) -> np.ndarray:
    v = np.asarray(embeddings, dtype=np.float32)
    n = np.linalg.norm(v, axis=1, keepdims=True)
    n[n == 0] = 1
    return v / n


def embed(textes: list[str], keep_alive: str = "30m", timeout: float = 300,
          modele: str | None = None) -> np.ndarray:
    """Vecteurs normalisés (float32), une ligne par texte ; bge-m3 (GPU) par défaut."""
    r = httpx.post(f"{config.OLLAMA}/api/embed", timeout=timeout,
                   json={"model": modele or config.MODELE_EMBED, "input": textes,
                         "keep_alive": keep_alive, "truncate": True})
    r.raise_for_status()
    return _normaliser(r.json()["embeddings"])


async def aembed(client: httpx.AsyncClient, textes: list[str], keep_alive: str = "60m") -> np.ndarray:
    """Vecteurs des questions, par bge-m3-cpu (le modèle de réponse reste sur la carte)."""
    r = await client.post(f"{config.OLLAMA}/api/embed", timeout=60,
                          json={"model": config.MODELE_EMBED_QUESTIONS, "input": textes,
                                "keep_alive": keep_alive, "truncate": True})
    r.raise_for_status()
    return _normaliser(r.json()["embeddings"])


def modeles_charges(timeout: float = 3) -> list[dict]:
    r = httpx.get(f"{config.OLLAMA}/api/ps", timeout=timeout)
    r.raise_for_status()
    return [{"nom": m.get("name"), "taille": m.get("size"), "vram": m.get("size_vram"),
             "jusqu_a": m.get("expires_at")} for m in r.json().get("models", [])]


def version(timeout: float = 3) -> str | None:
    try:
        return httpx.get(f"{config.OLLAMA}/api/version", timeout=timeout).json().get("version")
    except (httpx.HTTPError, ValueError):
        return None


def prechauffer(keep_alive: str = "60m", timeout: float = 180, modele: str | None = None) -> dict:
    """Charge le modèle de réponse (requête vide) et bge-m3-cpu, pour que la 1re question réponde vite."""
    r = httpx.post(f"{config.OLLAMA}/api/generate", timeout=timeout,
                   json={"model": modele or config.MODELE_CHAT, "keep_alive": keep_alive})
    r.raise_for_status()
    embed(["préchauffage"], keep_alive=keep_alive, modele=config.MODELE_EMBED_QUESTIONS)
    return r.json()


async def chat_flux(client: httpx.AsyncClient, messages: list[dict], modele: str | None = None,
                    keep_alive: str = "60m"):
    """Morceaux de la réponse ; REFLEXION pour chaque morceau de réflexion (texte jeté) ;
    le dernier élément est le dict final d'Ollama."""
    modele = modele or config.MODELE_CHAT
    reglages = config.MODELES_CHAT[modele]
    corps = {"model": modele, "messages": messages, "stream": True, "think": reglages["think"],
             "keep_alive": keep_alive, "options": dict(reglages["options"])}
    async with client.stream("POST", f"{config.OLLAMA}/api/chat", json=corps) as r:
        r.raise_for_status()
        async for ligne in r.aiter_lines():
            if not ligne.strip():
                continue
            d = json.loads(ligne)
            if d.get("error"):
                raise RuntimeError(d["error"])
            message = d.get("message") or {}
            if d.get("done"):
                d.pop("message", None)      # la réflexion n'est gardée nulle part
                yield d
                return
            morceau = message.get("content", "")
            if morceau:
                yield morceau
            elif message.get("thinking"):
                yield REFLEXION
