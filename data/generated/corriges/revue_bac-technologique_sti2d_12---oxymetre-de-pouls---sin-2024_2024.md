# Bac technologique STI2D — 12 - Oxymètre de pouls - SIN 2024 2024 · Revue

## Périmètre

Les deux versions sont des rédactions originales à partir du sujet d’oral de contrôle 2024-26-SIN. Le fichier `sujet.txt` a été lu en entier et les figures ont été vérifiées dans le `sujet.pdf` du même dossier. La revue couvre les dix questions et les huit documents techniques et ressources.

## Limites de l’extraction texte

L’extraction conserve les questions et une partie du dossier technique. Plusieurs figures y apparaissent sous forme d’une légende ou d’un titre sans leur contenu. Les solutions donnent les méthodes de calcul ou de lecture et les valeurs relevées dans les documents locaux.

| Question | Ce que permet le texte seul | Vérification dans le PDF local |
| --- | --- | --- |
| Q1 | Le texte de la figure 2, les termes proposés et le DTR1 permettent de compléter les quatre cadres. | La figure 2 (p. 3) confirme leur position. Le DTR3 (p. 8) associe la transmission à un appareil Bluetooth. |
| Q2 | Le produit du courant majorant de 40 mA par la durée à établir de 25 h donne la capacité de référence de 1 000 mAh. | L’étiquette du DTR2 (p. 7) confirme la valeur de **1 000 mAh par accumulateur AAA**. |
| Q3 | La borne de 25 h est donnée. La durée exigée est à lire dans le diagramme absent de l’extraction. | Le DTR4 (p. 8), exigence 1.4, fixe **24 h en fonctionnement continu**. |
| Q4 | Le texte donne le modèle de contact plan à pression uniforme. La force, la surface et le seuil sont portés par les figures. | La figure 3 (p. 4) donne **1,5 N** sur un appui de **4 cm²**. Le DTR4 (p. 8), exigence 1.2.1.1, impose une pression **inférieure à 5 kPa**. |
| Q5 | Les cinq octets sont transcrits. Leur affectation est définie par la table BCI du DTR5. | Le DTR5 (p. 9) indique que les bits 0 à 6 du cinquième octet codent la saturation. `0x62` donne **98 %**. |
| Q6 | Les adresses fournies pour la suite ont les trois premiers octets en commun. Le préfixe est à relever sur le schéma du réseau. | Le DTR6 (p. 9) fournit une adresse locale en **`/24`**. On en déduit le réseau **`192.168.1.0/24`** et la diffusion **`192.168.1.255`**. |
| Q7 | Les adresses décimales données pour la suite fournissent une paire candidate par conversion. Le DTR7 transcrit un exemple de trame Ethernet II. | Le schéma du DTR7 (p. 10) donne la position des champs. La capture de la p. 5 porte la source **`C0 A8 01 19`** et la destination **`C0 A8 01 14`**. |
| Q8 | L’énoncé donne les deux adresses et précise que la passerelle est le client qui envoie la requête. | La requête `POST /oxymeter` de la p. 5 confirme le sens de l’échange. |
| Q9 | Le texte décrit les deux groupes d’octets encadrés. Leur valeur est à lire dans la capture. | Les groupes **`39 38`** et **`36 38`** de la p. 5 se lisent **98** et **68** avec la table ASCII du DTR8 (p. 10). |
| Q10 | Le texte décrit la chaîne BLE, passerelle et serveur, ainsi que la fonction de stockage. | Les vérifications des Q2 à Q4 et la requête capturée étayent les trois volets de la conclusion. |

## Points vérifiés

- **Autonomie, Q2 et Q3.** Le calcul prend 1 000 mAh comme capacité disponible et 40 mA comme majorant. La mention « 4× » du DTR2 décrit le contenu de l’emballage. La comparaison porte sur la durée en fonctionnement continu.
- **Pression, Q4.** Les deux forces représentées s’appliquent à des faces opposées. Le calcul prend la force normale exercée sur l’appui du capteur et son aire, ce qui donne 3 750 Pa. Le seuil du DTR4 est une inégalité stricte.
- **Repères des figures, Q7 et Q9.** La page 5 nomme « figure 4 » la capture Wireshark. Le DTR1 de la page 7 réemploie ce numéro pour le schéma du capteur. Le DTR7 illustre le format Ethernet II avec son propre exemple. Les octets cités dans les solutions proviennent de la capture de la page 5.
- **Cohérence des mesures, Q5, Q9 et Q10.** Les champs BCI donnent 98 % et 68 battements par minute, les mêmes valeurs que les caractères ASCII du corps HTTP. La capture permet de vérifier le contenu et le destinataire de la requête. L’enregistrement en base est une fonction du serveur décrite dans l’énoncé.
