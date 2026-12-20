# ERC-721 — le standard des jetons non fongibles (NFT)

Source publique : EIP-721, « Non-Fungible Token Standard », eips.ethereum.org/EIPS/eip-721. Auteurs : William Entriken, Dieter Shirley, Jacob Evans, Nastassia Sachs. Créé le 24 janvier 2018, statut Final. Corpus figé le 20 décembre 2026 pour la démonstration du Knowledge Agent ; le texte ci-dessous restitue fidèlement le contenu du standard.

Le standard ERC-721 définit une interface commune pour les jetons non fongibles, aussi appelés NFT. Chaque jeton est unique et distinguables des autres : le standard fournit les fonctions de base pour suivre la propriété de chaque jeton et le transférer d'une adresse à une autre. La paire formée par l'adresse du contrat et l'identifiant du jeton (tokenId, un entier uint256) constitue un identifiant globalement unique sur la chaîne.

Tout contrat conforme à ERC-721 implémente les interfaces ERC721 et ERC165. L'interface ERC-165 permet aux autres contrats et aux portefeuilles de détecter quelles interfaces un contrat prend en charge ; l'identifiant d'interface d'ERC-721 vaut 0x80ac58cd.

La fonction balanceOf retourne le nombre de NFT détenus par une adresse donnée. La fonction ownerOf retourne l'adresse propriétaire d'un jeton identifié par son tokenId ; une requête sur un jeton inexistant doit échouer.

La fonction transferFrom déplace un jeton d'une adresse à une autre ; l'appelant doit être le propriétaire, une adresse approuvée ou un opérateur autorisé. La fonction safeTransferFrom effectue le même transfert en vérifiant, lorsque le destinataire est un contrat, qu'il sait recevoir des NFT : le contrat destinataire doit retourner la valeur 0x150b7a02 depuis sa fonction onERC721Received.

La fonction approve désigne une adresse autorisée à transférer un jeton précis. La fonction setApprovalForAll accorde à un opérateur le droit de gérer l'ensemble des jetons du propriétaire dans ce contrat ; getApproved retourne l'adresse approuvée pour un jeton donné.

Le standard définit trois événements : Transfer, émis à chaque changement de propriétaire d'un jeton (la création correspond à un transfert depuis l'adresse zéro) ; Approval, émis quand une adresse est approuvée pour un jeton ; ApprovalForAll, émis quand un opérateur est activé ou désactivé pour un propriétaire.

L'extension de métadonnées est optionnelle. Elle ajoute les fonctions name, symbol et tokenURI ; son identifiant d'interface vaut 0x5b5e139f. La fonction tokenURI retourne, pour un jeton donné, une URI pointant vers un document JSON de métadonnées décrivant le jeton : nom, description et image notamment.

L'extension d'énumération est également optionnelle, d'identifiant d'interface 0x780e9d63. Elle ajoute totalSupply, qui retourne le nombre total de jetons émis par le contrat, tokenByIndex, qui retourne le tokenId du jeton d'un rang donné dans l'ensemble du contrat, et tokenOfOwnerByIndex, qui retourne le tokenId du jeton d'un rang donné chez un propriétaire.

Le standard ERC-721 s'inspire du standard de jetons fongibles ERC-20, dont il reprend la logique d'approbations, en l'adaptant à des actifs uniques : là où ERC-20 suit des soldes interchangeables, ERC-721 suit la propriété de chaque jeton séparément.
