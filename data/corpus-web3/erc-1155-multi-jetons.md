# ERC-1155 — le standard multi-jetons

Source publique : EIP-1155, « Multi Token Standard », eips.ethereum.org/EIPS/eip-1155. Créé le 17 juin 2018, statut Final. Corpus figé le 20 décembre 2026 pour la démonstration du Knowledge Agent ; le texte ci-dessous restitue fidèlement le contenu du standard.

Le standard ERC-1155 définit une interface de contrat capable de gérer, dans un seul contrat déployé, n'importe quelle combinaison de jetons fongibles, de jetons non fongibles et d'autres configurations. Chaque type de jeton y est identifié par un identifiant numérique (id) ; le contrat suit, pour chaque identifiant, le solde de chaque adresse.

Cette conception répond à une limite des standards antérieurs : avec ERC-721, chaque collection de jetons non fongibles demande son propre contrat, ce qui multiplie les déploiements. Un seul contrat ERC-1155 peut porter une collection entière, mêlant des pièces uniques et des éditions en plusieurs exemplaires.

La fonction balanceOf retourne le solde d'une adresse pour un identifiant de jeton donné. La fonction balanceOfBatch retourne, en une seule requête, les soldes de plusieurs paires adresse-identifiant.

La fonction safeTransferFrom transfère une quantité donnée d'un jeton d'une adresse à une autre, avec vérification de réception lorsque le destinataire est un contrat. La fonction safeBatchTransferFrom transfère plusieurs types de jetons en une seule transaction, ce qui réduit les coûts et simplifie les échanges groupés.

La fonction setApprovalForAll accorde à un opérateur la gestion de l'ensemble des jetons du propriétaire dans le contrat, et isApprovedForAll indique si un opérateur est approuvé pour un compte donné. Le standard émet les événements TransferSingle pour un transfert d'un seul type de jeton et TransferBatch pour un transfert groupé.

Comme ERC-721, ERC-1155 prévoit une fonction uri qui retourne, pour un identifiant de jeton, l'adresse d'un document JSON de métadonnées décrivant le jeton. Les deux standards partagent ainsi la même logique de documentation des œuvres et des objets : le contrat suit les soldes et les transferts, le document de métadonnées décrit l'objet lui-même.
