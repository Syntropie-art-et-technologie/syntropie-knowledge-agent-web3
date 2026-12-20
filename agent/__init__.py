"""Agent IA documentaire — moteur de recherche et de réponse sourcée.

Le moteur ne dépend que de la bibliothèque standard Python : il indexe des
documents texte, retrouve les passages pertinents d'une question et compose
une réponse extractive accompagnée de citations vérifiables.
"""

from .index import DocumentIndex, Passage
from .qa import DocumentAgent

__all__ = ["DocumentIndex", "Passage", "DocumentAgent"]
