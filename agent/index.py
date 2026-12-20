"""Indexation TF-IDF de documents texte, en bibliothèque standard uniquement.

Le corpus est découpé en passages (paragraphes). Chaque passage devient un
vecteur TF-IDF ; une question est projetée dans le même espace et les
passages les plus proches (similarité cosinus) sont retournés avec leur
source exacte — c'est ce qui rend les citations de l'agent vérifiables.
"""

from __future__ import annotations

import math
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

# Mots-outils français et anglais : fréquents, peu discriminants.
STOPWORDS = {
    "le", "la", "les", "de", "des", "du", "un", "une", "et", "en", "au",
    "aux", "ce", "cette", "ces", "qui", "que", "quoi", "dont", "où", "il",
    "elle", "ils", "elles", "on", "nous", "vous", "je", "tu", "se", "sa",
    "son", "ses", "leur", "leurs", "par", "pour", "avec", "sans", "sur",
    "sous", "dans", "est", "sont", "être", "avoir", "à", "a", "y", "ne",
    "pas", "plus", "moins", "très", "aussi", "comme", "mais", "ou", "donc",
    "car", "si", "tout", "tous", "toute", "toutes", "même", "fait", "faire",
    "the", "a", "an", "and", "or", "of", "to", "in", "on", "for", "with",
    "is", "are", "was", "were", "be", "been", "it", "its", "this", "that",
    "what", "which", "who", "how", "when", "where",
}

_TOKEN_RE = re.compile(r"[a-z0-9àâäéèêëîïôöùûüç]+")


def normalize(text: str) -> str:
    """Minuscule + suppression des accents pour la comparaison."""
    text = text.lower().replace("œ", "oe").replace("æ", "ae")
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


def tokenize(text: str) -> list[str]:
    """Découpe un texte en jetons significatifs (sans mots-outils)."""
    raw = _TOKEN_RE.findall(normalize(text))
    return [t for t in raw if t not in STOPWORDS and len(t) > 1]


@dataclass
class Passage:
    """Un paragraphe de document, avec sa provenance exacte."""

    source: str          # nom du fichier d'origine
    index: int           # numéro du passage dans le fichier (1-based)
    text: str            # texte original, non normalisé
    vector: dict[str, float] = field(default_factory=dict)

    def citation(self) -> str:
        return f"[{self.source}, passage {self.index}]"


class DocumentIndex:
    """Index TF-IDF construit à partir d'un dossier de fichiers .txt/.md."""

    def __init__(self) -> None:
        self.passages: list[Passage] = []
        self.idf: dict[str, float] = {}

    # -- construction -----------------------------------------------------

    @classmethod
    def from_folder(cls, folder: str | Path) -> "DocumentIndex":
        index = cls()
        folder = Path(folder)
        files = sorted(folder.rglob("*.txt")) + sorted(folder.rglob("*.md"))
        for path in files:
            index.add_file(path)
        index._build()
        return index

    def add_file(self, path: str | Path) -> None:
        path = Path(path)
        text = path.read_text(encoding="utf-8")
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text)]
        for i, para in enumerate((p for p in paragraphs if p), start=1):
            self.passages.append(Passage(source=path.name, index=i, text=para))

    def _build(self) -> None:
        n = len(self.passages)
        doc_freq: dict[str, int] = {}
        tokenized: list[list[str]] = []
        for passage in self.passages:
            tokens = tokenize(passage.text)
            tokenized.append(tokens)
            for token in set(tokens):
                doc_freq[token] = doc_freq.get(token, 0) + 1
        # IDF lissé : log((1 + N) / (1 + df)) + 1 — jamais nul, jamais négatif.
        self.idf = {
            t: math.log((1 + n) / (1 + df)) + 1.0 for t, df in doc_freq.items()
        }
        for passage, tokens in zip(self.passages, tokenized):
            passage.vector = self._vectorize(tokens)

    def _vectorize(self, tokens: list[str]) -> dict[str, float]:
        if not tokens:
            return {}
        counts: dict[str, int] = {}
        for token in tokens:
            counts[token] = counts.get(token, 0) + 1
        vector = {
            t: (c / len(tokens)) * self.idf.get(t, 1.0) for t, c in counts.items()
        }
        norm = math.sqrt(sum(v * v for v in vector.values())) or 1.0
        return {t: v / norm for t, v in vector.items()}

    # -- recherche --------------------------------------------------------

    def search(self, query: str, top_k: int = 3) -> list[tuple[Passage, float]]:
        """Retourne les passages les plus proches de la question, triés."""
        q_vector = self._vectorize(tokenize(query))
        if not q_vector:
            return []
        scored = []
        for passage in self.passages:
            score = sum(
                weight * passage.vector.get(token, 0.0)
                for token, weight in q_vector.items()
            )
            if score > 0:
                scored.append((passage, score))
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:top_k]

    def __len__(self) -> int:
        return len(self.passages)
