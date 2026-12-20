"""Composition de réponses sourcées à partir des passages retrouvés.

L'agent est *extractif* : il ne génère aucun texte de son cru. Il sélectionne
les phrases des passages les plus pertinentes pour la question et les rend
avec leurs citations. Cette fidélité mécanique est un choix de conception :
chaque affirmation de la réponse peut être retracée jusqu'à sa source.

Pour brancher un modèle de langage génératif, c'est ici que cela se passe :
les passages retournés par `retrieve` forment le contexte, et le gabarit de
prompt de `build_prompt` encadre la génération (context engineering) en
imposant la citation des sources.
"""

from __future__ import annotations

import re

from .index import DocumentIndex, Passage, tokenize

_SENTENCE_RE = re.compile(r"[^.!?…]+[.!?…]")

# Gabarit de prompt utilisé si un LLM est branché sur l'agent : le contexte
# est borné aux passages retrouvés et la citation est obligatoire.
PROMPT_TEMPLATE = """Tu réponds à partir des seuls passages fournis.
Règles : cite chaque affirmation avec sa référence entre crochets ;
si les passages ne contiennent pas la réponse, dis-le simplement.

Passages :
{context}

Question : {question}
Réponse :"""


class DocumentAgent:
    """Agent question-réponse sourcé sur un index documentaire."""

    def __init__(self, index: DocumentIndex, top_k: int = 3) -> None:
        self.index = index
        self.top_k = top_k

    def retrieve(self, question: str) -> list[tuple[Passage, float]]:
        return self.index.search(question, top_k=self.top_k)

    def build_prompt(self, question: str) -> str:
        """Assemble le prompt contextualisé (prêt pour un LLM, ou pour audit)."""
        results = self.retrieve(question)
        context = "\n\n".join(
            f"{p.citation()} {p.text}" for p, _ in results
        ) or "(aucun passage pertinent)"
        return PROMPT_TEMPLATE.format(context=context, question=question)

    def answer(self, question: str) -> dict:
        """Réponse extractive : meilleures phrases + citations + sources.

        Retourne un dict JSON-sérialisable :
        {question, answer, citations: [...], sources: [{source, passage, score}]}
        """
        results = self.retrieve(question)
        if not results:
            return {
                "question": question,
                "answer": "Aucun passage pertinent dans les documents indexés.",
                "citations": [],
                "sources": [],
            }

        q_tokens = set(tokenize(question))
        ranked_sentences: list[tuple[float, str, Passage]] = []
        for passage, p_score in results:
            sentences = _SENTENCE_RE.findall(passage.text) or [passage.text]
            for sentence in sentences:
                sentence = sentence.strip()
                if not sentence:
                    continue
                overlap = len(q_tokens & set(tokenize(sentence)))
                ranked_sentences.append((overlap + p_score, sentence, passage))
        ranked_sentences.sort(key=lambda item: item[0], reverse=True)

        chosen: list[str] = []
        citations: list[str] = []
        sources: list[dict] = []
        seen_passages: set[tuple[str, int]] = set()
        for _, sentence, passage in ranked_sentences[:3]:
            chosen.append(sentence)
            key = (passage.source, passage.index)
            if key not in seen_passages:
                seen_passages.add(key)
                citations.append(passage.citation())
                sources.append(
                    {
                        "source": passage.source,
                        "passage": passage.index,
                        "score": round(
                            next(s for p, s in results if p is passage), 3
                        ),
                    }
                )

        answer_text = " ".join(chosen)
        if citations:
            answer_text += " " + " ".join(citations)
        return {
            "question": question,
            "answer": answer_text,
            "citations": citations,
            "sources": sources,
        }
