"""Tests du Knowledge Agent Web3 sur le corpus figé des standards publics."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from agent import DocumentAgent, DocumentIndex

CORPUS = Path(__file__).resolve().parent.parent / "data" / "corpus-web3"


class CorpusTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = DocumentIndex.from_folder(CORPUS)
        cls.agent = DocumentAgent(cls.index, top_k=3)

    def test_corpus_charge(self):
        # 4 documents publics figés, plusieurs passages chacun.
        self.assertGreaterEqual(len(self.index), 20)
        sources = {p.source for p in self.index.passages}
        self.assertEqual(len(sources), 4)

    def test_question_erc721_cite_sa_source(self):
        result = self.agent.answer("Quelles fonctions de transfert définit ERC-721 ?")
        self.assertTrue(result["citations"])
        self.assertIn("erc-721-jetons-non-fongibles.md", result["answer"])

    def test_question_redevances_cite_erc2981(self):
        result = self.agent.answer(
            "Comment le standard ERC-2981 signale-t-il les redevances du créateur ?"
        )
        self.assertTrue(result["citations"])
        self.assertIn("erc-2981-redevances-createurs.md", result["answer"])

    def test_question_metadonnees_retrouve_tokenuri(self):
        result = self.agent.answer("Que retourne la fonction tokenURI d'ERC-721 ?")
        self.assertTrue(result["sources"])
        self.assertIn("tokenURI", result["answer"])

    def test_question_hors_corpus_abstention(self):
        result = self.agent.answer("Quels ingrédients pour une soupe de légumes ?")
        self.assertEqual(result["citations"], [])
        self.assertIn("Aucun passage pertinent", result["answer"])

    def test_prompt_borne_avec_citations(self):
        prompt = self.agent.build_prompt("Qu'est-ce qu'un CID dans IPFS ?")
        self.assertIn("[ipfs-metadonnees-conservation.md, passage", prompt)
        self.assertIn("cite chaque affirmation", prompt)

    def test_citations_verifiables_dans_le_corpus(self):
        # Chaque citation retournée correspond à un passage réel du corpus.
        result = self.agent.answer("Que retourne la fonction royaltyInfo ?")
        passages = {(p.source, p.index) for p in self.index.passages}
        for source in result["sources"]:
            self.assertIn((source["source"], source["passage"]), passages)


if __name__ == "__main__":
    unittest.main()
