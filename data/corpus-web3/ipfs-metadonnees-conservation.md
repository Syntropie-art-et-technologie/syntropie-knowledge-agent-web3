# IPFS, métadonnées et conservation des œuvres numériques

Sources publiques : documentation IPFS (docs.ipfs.tech, concepts d'adressage par le contenu et de CID) et schéma de métadonnées JSON d'ERC-721 (EIP-721, extension de métadonnées). Corpus figé le 20 décembre 2026 pour la démonstration du Knowledge Agent ; le texte ci-dessous restitue fidèlement ces notions publiques.

Un NFT sépare deux couches : le contrat, qui suit la propriété et les transferts sur la chaîne, et le document de métadonnées, qui décrit l'œuvre elle-même. La fonction tokenURI d'ERC-721 (ou uri d'ERC-1155) retourne l'adresse de ce document, généralement un fichier JSON contenant le nom de l'œuvre, sa description et l'adresse de son image, auxquels s'ajoutent souvent des attributs structurés.

IPFS (InterPlanetary File System) est un protocole de stockage et d'adressage distribué. Au lieu d'adresser un fichier par son emplacement sur un serveur, IPFS l'adresse par son contenu : l'identifiant de contenu, ou CID, est une empreinte calculée à partir des données elles-mêmes. Deux fichiers identiques produisent le même CID ; toute modification du fichier produit un CID différent.

Cette propriété sert directement la conservation : un CID cité dans les métadonnées d'une œuvre garantit que le fichier retrouvé correspond exactement au fichier référencé. Quand le CID ne correspond plus, l'écart se détecte immédiatement, ce qui fait de l'adressage par le contenu un outil de contrôle d'intégrité pour les archives numériques.

Un contenu adressé par IPFS reste disponible tant qu'au moins un nœud du réseau le conserve et le sert. L'épinglage (pinning) désigne l'opération par laquelle un nœud s'engage à conserver un contenu durablement ; des services d'épinglage maintiennent les fichiers des collections pendant que leurs propriétaires gardent la maîtrise des références. Sans épinglage ni copie conservée, un contenu peut devenir introuvable même si son CID reste valide.

Pour une collection d'art numérique, une documentation solide combine donc trois éléments : le contrat et son standard (ERC-721, ERC-1155), le document de métadonnées JSON relié par tokenURI, et un stockage adressé par le contenu dont les CID sont inventoriés. L'inventaire des CID, des URI et des fichiers sources forme la base d'un registre de conservation vérifiable : chaque œuvre peut y être contrôlée, retrouvée et, si nécessaire, ré-épinglée.

La conservation des œuvres numériques suit ainsi une logique d'archive : identifier chaque objet de manière unique, documenter ses métadonnées, vérifier l'intégrité de ses fichiers et suivre leur disponibilité dans le temps. Les standards de jetons fournissent l'identification et la documentation ; les outils d'archivage fournissent la vérification et le suivi.
