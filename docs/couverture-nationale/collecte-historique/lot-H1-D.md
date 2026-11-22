# Lot H1-D — ingénieurs, agro-véto, post-bac, sessions 2000–2014

Relevé du 22 novembre 2026, par une session Claude. Sortie : `lot-H1-D.tsv` (754 lignes, 20 colonnes).
Aucun corrigé rédigé, aucun PDF committé, rien publié.

## Ce qui est couvert
- **Mines-Ponts 2014** : 20 sujets du zip annuel officiel (`concoursminesponts.fr/annales/`), page de garde lue avec pypdf. Pas de rapport d'écrit publié avant 2021 (page Archives).
- **ENS (Ulm, Lyon, Paris-Saclay) 2007–2014** : 654 liens relevés sur les pages officielles « Rapports et sujets » d'ens.psl.eu (sciences : MPI, PC, INFO, BCPST, second concours). Tous vérifiés par `collecter_manifeste.py` : 653 `trouve`, 1 `douteux` (PDF illisible : `2010_sc_sujet_bio_bioch_u.pdf`). L'épreuve est déduite du nom de fichier : l'identité exacte se lit dans la colonne `preuve`. Les rapports oraux et de TIPE y sont inclus. Les pages 2011 BCPST et INFO ne sont pas listées par le site.
- **CCP (aujourd'hui CCINP) 2014** : 63 documents (MP, PC, PSI, TSI, épreuves communes, quelques rapports d'oral), tous vérifiés. Seule la session 2014 existe sur le site. Le sujet « MP-Math2 » apparaît aussi sur la page PC : à contrôler.
- Les X-ENS MP 2010–2014 (sujets et rapports) sont déjà au registre `manifest.py` : non refaits ici.

## Absent (cherché, pas trouvé)
Une ligne `absent` par banque, avec la page consultée : Centrale-Supélec (dès 2017), Banque PT (2017), e3a (2019), ATS (2018), G2E (2018), Agro-Véto (2015), Geipi (2021), X (2020, hors rapports ENS), CCP (avant 2014), Mines-Ponts (avant 2014), ENS (avant 2007).

## Captures de l'archive web (consigne de la session de coordination)
Pour Centrale-Supélec (2011-01-11), Banque PT (2013-01-06), CCP (2010-12-27), e3a (2010-11-13), Avenir (2014-05-17), Fesic (2013-01-04), Advance (2011-10-23) et ENAC (2013-01-02), l'API `archive.org/wayback/available` renvoie une capture d'époque : la ligne est `bloque`, son `url` est cette capture, la `remarque` commence par `archive web de <URL officielle>, capture du <date>` et dit « à récupérer à la main ». Ce sont des pages d'accueil : le PDF attendu n'est pas identifié, rien n'a été ouvert. Pas de capture ≤ 2014 pour Mines-Ponts 2000–2013 (reste `absent`), Puissance Alpha (2018), SCAV (2025) ni ENS (2020). Les écoles militaires post-bac : aucune annale ancienne repérée (une ligne `absent`).

## Hôtes et limites
- **Archive web non joignable** : `web.archive.org` coupe la connexion depuis cet environnement, l'API CDX est refusée ; seule l'API « available » répond. Les pages officielles disparues n'ont donc pas été consultées : les `absent` ne prouvent rien sur ces sessions.
- `www.ccinp.fr` injoignable (HTTP 502) ; le site utilisé est `concours-commun-inp.fr`.
- Pas de rapports de TPC/MPI en 2014 sur CCP, pas d'ENS lettres (hors lot D).

## Comptes par statut
trouve 736 (ENS 653, CCP 63, Mines-Ponts 20) · bloque 8 · absent 9 · douteux 1.

## Reste à faire
- Ouvrir à la main les captures `bloque` ci-dessus (Internet Archive) depuis un poste qui y accède, et en tirer les PDF.
- Avenir, Fesic, Puissance Alpha, Advance, SCAV Licence/Apprentissage, ENAC, écoles militaires : seulement le niveau « page d accueil archivée » ; aucune annale identifiée.
- Contrôler la correspondance épreuve / page de garde des lignes ENS ; relire le doublon `rapport` des oraux.
- Sessions 2000–2006 de l'ENS ; ENS lettres (lot E).
