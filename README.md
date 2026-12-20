# syntropie-knowledge-agent-web3 — un assistant documentaire IA pour la documentation Web3

*Un projet du laboratoire public de [Syntropie](https://syntropie.netlify.app), agence de production et d'ingénierie culturelle — Paris.*
*Contact : syntropie.art@gmail.com · GitHub : [Syntropie-art-et-technologie](https://github.com/Syntropie-art-et-technologie)*

---

## Français

### Ce que démontre ce projet

La méthode **M05 — Assistant documentaire IA pour produits Web3** du chantier « Automatisation et économie crypto 2027 » de Syntropie (dossier Sintropia > IA, 03 Offres et commercial) : un assistant capable de répondre aux questions des utilisateurs à partir d'une documentation officielle, **avec citations vérifiables des sources**. C'est le produit pilote « Syntropie Knowledge Agent » du plan d'actions de janvier 2027, construit en avance de phase le 20 décembre 2026.

L'assistant reprend le moteur de l'[agent documentaire](https://github.com/Syntropie-art-et-technologie/agent-ia-documentaire) du laboratoire — indexation TF-IDF en bibliothèque standard, réponses **extractives** : l'agent compose ses réponses à partir des phrases mêmes des documents et cite chaque passage (fichier et numéro de passage). Chaque affirmation se retrace jusqu'à sa source.

### Le corpus de démonstration

Quatre documents publics, figés localement le 20 décembre 2026 dans `data/corpus-web3/`, chacun portant sa source en tête :

| Document | Source publique |
|---|---|
| `erc-721-jetons-non-fongibles.md` | EIP-721, Non-Fungible Token Standard (Final, 2018) |
| `erc-1155-multi-jetons.md` | EIP-1155, Multi Token Standard (Final, 2018) |
| `erc-2981-redevances-createurs.md` | EIP-2981, NFT Royalty Standard (Final, 2020) |
| `ipfs-metadonnees-conservation.md` | Documentation IPFS (adressage par le contenu, CID) et schéma de métadonnées ERC-721 |

Pointez `--docs` sur n'importe quel dossier de fichiers `.txt` ou `.md` pour indexer la documentation de votre propre produit : le même moteur sert alors d'assistant de support, de base de connaissances interne ou d'outil de conformité documentaire.

### Architecture

```
syntropie-knowledge-agent-web3/
├── agent/
│   ├── index.py   # indexation TF-IDF, découpage en passages, recherche cosinus
│   └── qa.py      # composition extractive + gabarit de prompt (context engineering)
├── cli.py         # interface en ligne de commande (ask / search / prompt)
├── data/corpus-web3/  # corpus figé : 4 documents publics sourcés
└── tests/         # tests unitaires (unittest, bibliothèque standard)
```

Le **gabarit de prompt** (`agent/qa.py`, commande `prompt`) montre le branchement d'un modèle de langage génératif : le contexte est borné aux passages retrouvés et la citation y est obligatoire — le pattern déployé dans l'offre d'assistant documentaire de Syntropie (prototype 1 200–1 800 €, installation complète 2 000–5 000 €, maintenance 200–900 €/mois — estimations, chantier crypto 2027).

### Utilisation

Aucune dépendance (Python 3.10+) :

```bash
python cli.py ask "Quelles fonctions de transfert définit ERC-721 ?"
python cli.py search "redevances créateur"
python cli.py prompt "Comment retrouve-t-on les métadonnées d'un NFT ?"
python cli.py ask "Que retourne la fonction royaltyInfo ?" --json
```

Tests :

```bash
python -m unittest discover -s tests -v
```

Résultats d'exécution réels : voir [RESULTATS.md](RESULTATS.md).

### Périmètre

Assistant de documentation en lecture seule : il répond depuis les documents indexés, cite ses sources et s'abstient quand le corpus ne contient pas la réponse. Il ne collecte aucune clé privée, n'exécute aucune transaction et ne donne aucun conseil en investissement.

---

## English

**Syntropie Knowledge Agent — Web3 edition.** A source-cited documentation assistant (Syntropie method M05) applied to a frozen corpus of public Web3 standards: EIP-721, EIP-1155, EIP-2981 and IPFS content addressing. The engine is extractive TF-IDF over the Python standard library: answers are composed from the documents' own sentences, each with a verifiable citation (file and passage number), and the agent abstains when the corpus holds no answer. Point `--docs` at any folder of `.txt`/`.md` files to index your own product documentation. Read-only by design: no key collection, no transactions, no investment advice. Real run results in [RESULTATS.md](RESULTATS.md).
