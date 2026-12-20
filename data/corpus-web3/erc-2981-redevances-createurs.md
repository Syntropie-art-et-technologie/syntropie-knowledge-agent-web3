# ERC-2981 — le standard des redevances pour les NFT

Source publique : EIP-2981, « NFT Royalty Standard », eips.ethereum.org/EIPS/eip-2981. Auteurs : Zach Burks, James Morgan, Blaine Malone, James Seibel. Créé le 15 septembre 2020, statut Final ; requiert ERC-165. Corpus figé le 20 décembre 2026 pour la démonstration du Knowledge Agent ; le texte ci-dessous restitue fidèlement le contenu du standard.

Le standard ERC-2981 définit une manière uniforme de retrouver les informations de redevance attachées à un jeton non fongible. Il permet à un contrat NFT de signaler le montant à verser au créateur ou au détenteur des droits chaque fois que le jeton est vendu ou revendu, de façon lisible par toutes les places de marché et tous les participants de l'écosystème.

L'interface du standard tient en une fonction, royaltyInfo, qui reçoit un tokenId et un prix de vente (salePrice) et retourne deux valeurs : l'adresse destinataire de la redevance (receiver) et le montant dû (royaltyAmount). L'identifiant d'interface ERC-165 du standard vaut 0x2a55205a : un contrat qui l'implémente retourne vrai pour supportsInterface(0x2a55205a).

Le montant de la redevance est toujours un pourcentage du prix de vente : le contrat calcule royaltyAmount à partir du salePrice reçu, dans la même unité monétaire que ce prix, et le pourcentage appliqué reste le même quel que soit le prix. Les taux s'expriment couramment en points de base : 100 points de base valent 1 %, donc 500 points de base valent 5 % et 10 000 points de base valent 100 %.

Le paiement de la redevance reste volontaire. Les mécanismes de transfert comme transferFrom déplacent des jetons entre portefeuilles sans toujours correspondre à une vente ; le standard signale donc l'information de redevance et laisse aux places de marché le soin de la mettre en œuvre. Les places de marché qui prennent en charge le standard lisent royaltyInfo au moment de la vente et versent la redevance au destinataire indiqué.

Le standard s'applique aux contrats compatibles ERC-721 et ERC-1155, sans exiger cette compatibilité : ERC-2981 constitue un standard de redevance universel, utilisable pour de nombreux types d'actifs. Chaque jeton peut porter son propre taux et son propre destinataire, puisque le tokenId fait partie des paramètres de royaltyInfo.

Avant ERC-2981, chaque place de marché conservait ses propres réglages de redevances et un créateur devait configurer ses frais sur chaque plateforme séparément. Le standard déplace cette information dans le contrat du jeton lui-même, où toute place de marché peut la lire : la redevance suit le jeton au lieu de rester attachée à une plateforme.
