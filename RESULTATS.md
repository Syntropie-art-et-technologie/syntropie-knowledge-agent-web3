# Résultats d'exécution — syntropie-knowledge-agent-web3

Exécutions réelles du 20 décembre 2026 (Python 3.12.3).

## Tests

```
$ python3 -m unittest discover -s tests
Ran 7 tests in 0.005s
OK
```

7 tests : chargement du corpus figé (4 documents publics, 35 passages indexés), question ERC-721 citant sa source, question redevances citant ERC-2981, question métadonnées retrouvant tokenURI, question hors corpus soldée par une abstention sans citation, gabarit de prompt borné avec citations, et vérification que chaque citation retournée correspond à un passage réel du corpus.

## Session de démonstration (CLI, corpus Web3 par défaut)

```
$ python3 cli.py ask "Quelles fonctions de transfert définit ERC-721 ?"
L'interface ERC-165 permet aux autres contrats et aux portefeuilles de détecter
quelles interfaces un contrat prend en charge ; l'identifiant d'interface
d'ERC-721 vaut 0x80ac58cd. Le standard ERC-721 définit une interface commune
pour les jetons non fongibles, aussi appelés NFT. Tout contrat conforme à
ERC-721 implémente les interfaces ERC721 et ERC165.
[erc-721-jetons-non-fongibles.md, passage 4] [erc-721-jetons-non-fongibles.md, passage 3]

$ python3 cli.py ask "Comment le standard ERC-2981 signale-t-il les redevances du créateur ?"
# ERC-2981 — le standard des redevances pour les NFT. Avant ERC-2981, chaque
place de marché conservait ses propres réglages de redevances et un créateur
devait configurer ses frais sur chaque plateforme séparément. Le standard
ERC-2981 définit une manière uniforme de retrouver les informations de
redevance attachées à un jeton non fongible.
[erc-2981-redevances-createurs.md, passage 1] [erc-2981-redevances-createurs.md, passage 8]
[erc-2981-redevances-createurs.md, passage 3]

$ python3 cli.py ask "Quels ingrédients pour une soupe de légumes ?"
Aucun passage pertinent dans les documents indexés.
```

Le corpus de démonstration (35 passages) fige quatre documents publics — EIP-721, EIP-1155, EIP-2981 et la documentation IPFS sur l'adressage par le contenu — chacun portant sa source en tête de fichier. L'agent répond depuis ces seuls documents, cite fichier et passage, et s'abstient quand le corpus ne contient pas la réponse.
