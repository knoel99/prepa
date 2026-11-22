# Lot H1-D — ingénieurs, agro-véto, post-bac, sessions 2000–2014

Relevé du 22 novembre 2026, par une session Claude. Sortie : `lot-H1-D.tsv` (748 lignes, 20 colonnes).
Aucun corrigé rédigé, aucun PDF committé, rien publié.

## Ce qui est couvert
- **Mines-Ponts 2014** : 20 sujets du zip annuel officiel (`concoursminesponts.fr/annales/`), page de garde lue avec pypdf. Pas de rapport d'écrit publié avant 2021 (page Archives).
- **ENS (Ulm, Lyon, Paris-Saclay) 2007–2014** : 654 liens relevés sur les pages officielles « Rapports et sujets » d'ens.psl.eu (sciences : MPI, PC, INFO, BCPST, second concours). Tous vérifiés par `collecter_manifeste.py` : 653 `trouve`, 1 `douteux` (PDF illisible : `2010_sc_sujet_bio_bioch_u.pdf`). L'épreuve est déduite du nom de fichier : l'identité exacte se lit dans la colonne `preuve`. Les rapports oraux et de TIPE y sont inclus. Les pages 2011 BCPST et INFO ne sont pas listées par le site.
- **CCP (aujourd'hui CCINP) 2014** : 63 documents (MP, PC, PSI, TSI, épreuves communes, quelques rapports d'oral), tous vérifiés. Seule la session 2014 existe sur le site. Le sujet « MP-Math2 » apparaît aussi sur la page PC : à contrôler.
- Les X-ENS MP 2010–2014 (sujets et rapports) sont déjà au registre `manifest.py` : non refaits ici.

## Absent (cherché, pas trouvé)
Une ligne `absent` par banque, avec la page consultée : Centrale-Supélec (dès 2017), Banque PT (2017), e3a (2019), ATS (2018), G2E (2018), Agro-Véto (2015), Geipi (2021), X (2020, hors rapports ENS), CCP (avant 2014), Mines-Ponts (avant 2014), ENS (avant 2007).

## Hôtes et limites
- **Archive web non joignable** : `web.archive.org` coupe la connexion depuis cet environnement, l'API CDX est refusée ; seule l'API « available » répond. Les pages officielles disparues n'ont donc pas été consultées : les `absent` ne prouvent rien sur ces sessions.
- `www.ccinp.fr` injoignable (HTTP 502) ; le site utilisé est `concours-commun-inp.fr`.
- Pas de rapports de TPC/MPI en 2014 sur CCP, pas d'ENS lettres (hors lot D).

## Comptes par statut
trouve 716 · absent 11 · douteux 1 (l'ENS compte 653 trouve + 1 douteux ; CCP 63 ; Mines-Ponts 20).

## Reste à faire
- Archive web (Internet Archive) pour Centrale-Supélec, PT, CCP, e3a, Mines-Ponts 2000–2013, depuis un poste qui y accède.
- Banques non regardées : Avenir, Fesic, Puissance Alpha, Advance, SCAV Licence/Apprentissage, ENAC, écoles militaires (sites injoignables ou sans annales anciennes repérées).
- Contrôler la correspondance épreuve / page de garde des lignes ENS ; relire le doublon `rapport` des oraux.
- Sessions 2000–2006 de l'ENS ; ENS lettres (lot E).
