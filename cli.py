#!/usr/bin/env python3
"""Interface en ligne de commande du Knowledge Agent Web3.

Exemples :
    python cli.py --docs data/corpus-web3 ask "Quelles fonctions définit le standard ERC-721 ?"
    python cli.py --docs data/corpus-web3 search "redevances créateur"
    python cli.py --docs data/corpus-web3 prompt "Comment les métadonnées d'un NFT sont-elles retrouvées ?"
    python cli.py --docs data/corpus-web3 ask "..." --json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from agent import DocumentAgent, DocumentIndex


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Agent documentaire Web3 — réponses sourcées sur la documentation publique des standards de jetons."
    )
    parser.add_argument(
        "--docs",
        default="data/corpus-web3",
        help="Dossier de documents .txt/.md à indexer (défaut : data/corpus-web3)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub_parsers = {}
    for name in ("ask", "search", "prompt"):
        sub_parser = sub.add_parser(name)
        sub_parser.add_argument("question", help="La question à poser")
        sub_parser.add_argument(
            "--top-k", type=int, default=3, help="Nombre de passages retenus"
        )
        sub_parsers[name] = sub_parser
    sub_parsers["ask"].add_argument(
        "--json", action="store_true", help="Sortie JSON"
    )
    args = parser.parse_args(argv)

    docs = Path(args.docs)
    if not docs.is_dir():
        print(f"Dossier introuvable : {docs}", file=sys.stderr)
        return 2

    index = DocumentIndex.from_folder(docs)
    agent = DocumentAgent(index, top_k=args.top_k)
    print(f"# {len(index)} passages indexés depuis {docs}", file=sys.stderr)

    if args.command == "ask":
        result = agent.answer(args.question)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(result["answer"])
    elif args.command == "search":
        for passage, score in agent.retrieve(args.question):
            print(f"{score:.3f}  {passage.citation()}  {passage.text[:110]}…")
    elif args.command == "prompt":
        print(agent.build_prompt(args.question))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
