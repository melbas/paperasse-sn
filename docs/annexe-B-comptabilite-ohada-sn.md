# B — Comptabilité et droit des sociétés OHADA / Sénégal (recherche documentaire vérifiée)

**Date de recherche : 02/12/2026 · Monnaie : FCFA · Langue : FR · Zéro code produit — livrable = ce document.**

**Méthode et limites d'honnêteté** : cette recherche a été faite en se branchant directement sur les textes officiels (AUSCGIE texte intégral, AUDCIF texte intégral, CGI sénégalais texte intégral, guide APIX, eRegulations APIX/CNUCED, loi 2009-23 texte intégral, données GitHub réelles). Les moteurs de recherche web généraux étaient indisponibles/altérés pendant la session (résultats pollués ou bloqués), ce qui a limité l'accès aux sources « pratiques » secondaires (guides de cabinets, forums, presse). Chaque affirmation est donc étiquetée : **TEXTE OFFICIEL** (vérifiée dans le texte), **SOURCE OFFICIELLE** (institution officielle, page vérifiée), **SOURCE SECONDAIRE** (guide sérieux, vérifié) ou **NON VÉRIFIÉ — à confirmer**.

---

## 0. Réponses rapides (TL;DR)

| Question | Réponse vérifiée |
|---|---|
| SYSCOHADA révisé en vigueur au Sénégal depuis quand ? | 1er janvier 2018 (comptes personnels) ; 1er janvier 2019 (consolidés/combinés/IFRS) — TEXTE OFFICIEL (ohada.org) |
| 3 systèmes (normal/allégé/SMT) ? | **FAUX pour le révisé** : l'AUDCIF a **supprimé le système allégé**. Il reste **2 systèmes** : normal (par défaut) + SMT (seuils CA 60M/40M/30M FCFA selon négoce/artisanal/services) — TEXTE OFFICIEL |
| Nombre de comptes du plan ? | Classes 1-8 + classe 9 (engagements/analytique). Total officiel exact : NON VÉRIFIÉ. Le dataset open-source le plus complet compté pendant la recherche : **≈1 357 comptes** |
| Équivalent FEC français au Sénégal ? | **Oui, mécanisme prévu mais optionnel et sans format public** : CGI SN prévoit la remise de « fichiers des écritures comptables » dématérialisés pour les comptabilités informatisées (documents visés à l'art. 635), normes fixées par **décision du ministre chargé des finances** (texte non localisé = NON VÉRIFIÉ) — TEXTE OFFICIEL (CGI art. 641 II) |
| SAS en droit OHADA ? | Oui — consacrée par l'AUSCGIE révisé du 30/01/2014, en vigueur 05/05/2014 ; capital libre ; pas d'appel public à l'épargne — TEXTE OFFICIEL |
| CAC obligatoire SARL ? | Oui si **2 des 3** : bilan > 125 M, CA > 250 M, effectif > 50 (AUSCGIE art. 376). SAS : idem + sociétés liées par contrôle (art. 853-13). SA : toujours — TEXTE OFFICIEL |
| Syndic de copropriété au Sénégal ? | Loi n° 88-04 (statut de la copropriété) + **loi n° 2009-23 (code de la construction)** : carte professionnelle obligatoire « Carte de syndic de copropriété professionnel » — TEXTE OFFICIEL |
| Créer une SARL : combien, combien de temps ? | Officiel : 24 h au guichet APIX (hors notaire) / 6 jours (mesure Banque mondiale DB2020). Coût pièces officielles ≈ 140-160 k FCFA + émoluments notaire (70 k pour capital ≤ 5 M) — SOURCES OFFICIELLES |

---

## 1. SYSCOHADA révisé au Sénégal

### 1.1 Cadre et dates — TEXTE OFFICIEL

- **Instrument** : Acte uniforme relatif au droit comptable et à l'information financière (**AUDCIF**), adopté le **26 janvier 2017** à Brazzaville, publié au J.O. OHADA le **15 février 2017**, en vigueur le **1er janvier 2018** pour les comptes personnels (personnes physiques et morales) et le **1er janvier 2019** pour les comptes consolidés, combinés et les états financiers IFRS.
  Source : https://www.ohada.org/acte-uniforme-relatif-au-droit-comptable-et-a-linformation-financiere-audcif/
- Il remplace l'Acte uniforme du **24 mars 2000** portant organisation et harmonisation des comptabilités (SYSCOHADA initial, appliqué à partir de 2001). Source secondaire (dates 2000/2001) : https://www.finaia.co/guide-ohada/syscohada
- **Le Sénégal est membre OHADA depuis le 18 septembre 1995** ; l'OHADA compte 17 États membres en 2026. SOURCE OFFICIELLE : guide du créateur d'entreprise APIX (https://investinsenegal.sn/wp-content/uploads/2026/10/guide-apix-du-createur-dentreprise-v2026.pdf)
- Texte intégral AUDCIF + SYSCOHADA révisé consulté pendant la recherche (miroir PDF) : https://www.msg-innov.online/gallery/ACTE%20UNIFORME%20SYSCOHADA%20REVISE.pdf (téléchargement officiel : biblio.ohada.org, notice id=4847, voir §8).

### 1.2 Plan comptable général OHADA (PCGO)

- **Structure en classes** (TEXTE OFFICIEL — article 18 AUDCIF + Guide d'application OHADA https://www.ohada.com/uploads/actualite/3504/Guide-d-application-du-SYSCOHADA.pdf) :
  - **Classes 1 à 5** : comptes de bilan (1 ressources durables, 2 actif immobilisé, 3 stocks, 4 tiers, 5 trésorerie).
  - **Classe 6 (charges) et 7 (produits)** : gestion.
  - **Classe 8** : comptes « Hors Activités Ordinaires » (HAO) et autres charges/produits — comptes **impairs (81, 83, 85, 87, 89)** pour les charges « entrantes », **pairs (82, 84, 86, 88)** pour les produits « sortants » (Guide d'application OHADA, vérifié dans le texte).
  - **Classe 9** : engagements hors bilan et comptabilité analytique (Guide d'application, vérifié).
  - Codification décimale : chaque classe est subdivisée en comptes à 2 chiffres ; subdivisions jusqu'à 7-8 chiffres (nature, fonction, « nomenclature » du Manuel, p. 1083 citée par le Guide d'application).
- **Nombre total de comptes** : le total officiel exact est **NON VÉRIFIÉ — à confirmer** (à extraire de la nomenclature du Manuel SYSCOHADA révisé, papier). Mesure réelle faite pendant cette recherche sur le dataset open-source le plus complet trouvé (repo `ohadakit`, licence Apache-2.0) : **1 357 comptes** répartis par classe : cl.1=157, cl.2=299, cl.3=73, cl.4=235, cl.5=99, cl.6=259, cl.7=120, cl.8=56, cl.9=59. Source : https://github.com/Dahkenangnon/ohadakit (fichiers `src/data/ohada/class-*.ts`, comptés programmatiquement le 02/12/2026).
- Version « entités à but non lucratif » : **SYCEBUNOL** (système OHADA dédié, projet ONEC/Sénégal) — document de travail complet : https://kof-experts.sn/wp-content/uploads/2024/04/SYSTEME-COMPTABLE-DES-ENTITES-A-BUT-NON-LUCRATIF-SYCEBUNOL-PROJET-ONEC.pdf

### 1.3 Les systèmes comptables : **2 systèmes, pas 3** — point de vigilance majeur

- **TEXTE OFFICIEL (AUDCIF art. 11 — systèmes — et art. 13 — seuils)** : « les systèmes de présentation des états financiers annuels et la tenue des comptes admises sont le **Système normal** et le **Système minimal de trésorerie (SMT)** ». Toute entité est, sauf exception liée à sa taille, soumise au Système normal ; les petites entités y sont assujetties **sauf option** (art. 13).
- **Seuils d'éligibilité SMT (CA hors taxes annuel)** — TEXTE OFFICIEL (texte de l'acte, vérifié mot à mot) :
  - **60 millions FCFA** pour les entités de **négoce** ;
  - **40 millions FCFA** pour les entités **artisanales et assimilées** ;
  - **30 millions FCFA** pour les entités de **services**.
  - (Entités à but non lucratif : ressources annuelles ≤ 30 M FCFA chacune — SYCEBUNOL art. 6.)
- **Le « système allégé » de l'ancien SYSCOHADA (2000) a été supprimé** : ohada.org (page officielle AUDCIF) : « l'abandon corrélatif du système intermédiaire que constituait le système allégé » + « relèvement substantiel du montant du chiffre d'affaires en deçà duquel les petites entités sont éligibles au SMT ». **Piège fréquent** : de nombreux guides/anciens cours listent encore « normal / allégé / SMT » — c'est le droit de 2000, abrogé depuis 2018.
- SMT = comptabilité de trésorerie « en droits constatés », recettes/dépenses uniquement (Guide d'application OHADA : « à l'exception du S.M.T., qui n'enregistre que les recettes et les dépenses… »).

### 1.4 États financiers exigés

- **Système normal — jeu complet** (TEXTE OFFICIEL, structure du SYSCOHADA révisé, TITRE X du manuel : « Bilan du Système Normal / Compte de résultat / Tableau des flux de trésorerie / Notes annexes » ; confirmé par Finaia) :
  1. **Bilan** ; 2. **Compte de résultat** ; 3. **Tableau des flux de trésorerie (TFT)** — qui **remplace le TAFIRE** de l'ancien référentiel ; 4. **Notes annexes**.
- **SMT** : bilan et compte de résultat simplifiés + notes annexes spécifiques (TITRE X du manuel SYSCOHADA révisé, chap. 1051-1057).
- **Calendrier (TEXTE OFFICIEL AUSCGIE)** : états financiers et rapport de gestion transmis aux commissaires aux comptes **45 jours au moins avant l'AGO** ; assemblée statuant sur les comptes **dans les 6 mois de la clôture** (art. 140 AUSCGIE ; idem SARL art. 348). Dépôt des états approuvés au **greffe** (dépôt électronique expressément prévu dans le texte).
- **Dépôt fiscal** (TEXTE OFFICIEL CGI SN, texte loi 2013-08, à confirmer sur le CGI consolidé courant) : dépôt à l'administration fiscale, en même temps que la déclaration de résultats, de **5 exemplaires** des états et documents selon le cadre comptable applicable (art. 31 CGI, qui renvoyait en 2013 au « règlement relatif au droit comptable UEMOA/SYSCOA »).
- Entités cotées / appel public à l'épargne : états financiers **IFRS en sus** des comptes SYSCOHADA (TEXTE OFFICIEL AUDCIF — ohada.org).
- Conservation des pièces : 10 ans (SOURCE SECONDAIRE Finaia ; durée codifiée dans l'AUDCIF — article exact **NON VÉRIFIÉ — à confirmer**, vraisemblablement art. 22).

### 1.5 Tableaux fiscaux TAF1-TAF7

- **Ce qui est établi** : la liasse SYSCOHADA remise à l'administration comprend, à côté des états personnels, des **états fiscaux** (« états financiers annuels personnels et fiscaux », pratique OHADA constante ; les tableaux « TAF » sont annexés aux états financiers et servent au passage du résultat comptable au résultat fiscal). Le CGI exige la production des documents du cadre comptable avec la déclaration de résultats (§1.4).
- **La description détaillée TAF1-TAF7** (à savoir : TAF1 = détermination du résultat fiscal ; TAF2 = plus/moins-values de cession ; TAF3-TAF7 = régimes spécifiques, dépenses non déductibles, amortissements, déficits reportables) est **NON VÉRIFIÉ — à confirmer** dans cette session : aucune source en ligne accessible ne liste les 7 tableaux mot à mot (ils figurent dans le **Manuel SYSCOHADA révisé** imprimé et dans les liasses fiscales nationales). À confirmer avant toute production : Manuel SYSCOHADA révisé (états financiers fiscaux) + formulaires DGI Sénégal (impots.gouv.sn — site inaccessible depuis cet environnement).
- Rappel utile au cabinet : le CGI sanctionne « erreurs, omissions ou inexactitudes dans la comptabilisation » et le « rejet de comptabilité » (art. 611, TEXTE OFFICIEL) — les états fiscaux annexes font partie du périmètre de contrôle.

---

## 2. Équivalent sénégalais du FEC français — **il existe, mais optionnel et sans format public**

**TEXTE OFFICIEL — CGI sénégalais** (texte intégral loi 2013-08 du 27/12/2012, PDF : https://a-tla.org/sites/default/files/2025-11/Code-Ge%CC%81ne%CC%81ral-des-Impo%CC%82ts%20-%20Senegal.pdf ; version consolidée courante sur impots.gouv.sn — site inaccessible depuis cet environnement, à confirmer) :

- **Art. 641 (II)** : « Lorsque la comptabilité est tenue au moyen de systèmes informatisés, le contribuable **peut** présenter les documents comptables visés à l'article **635** en remettant, **sous forme dématérialisée répondant à des normes fixées par décision du ministre chargé des finances**, une copie des **fichiers des écritures comptables** établies conformément à la réglementation comptable en vigueur. » *(citation restaurée conformément au texte primaire — audit 02/12/2026)*
  - Donc : le « FEC sénégalais » **existe dans le texte** (même dénomination : « fichiers des écritures comptables »), mais (a) c'est une **faculté du contribuable** — pas une obligation autonome comme le FEC français, (b) le **format** est renvoyé à un **arrêté** : **l'arrêté d'application (état général/état détaillé, structure 18 colonnes, etc.) : NON VÉRIFIÉ — à confirmer** (non localisé pendant la recherche).
- **Procédure de contrôle sur comptabilité informatisée** (TEXTE OFFICIEL, CGI art. 574-576 zone « vérification de comptabilité ») : les agents indiquent par écrit la nature des investigations ; le contribuable **formalise par écrit son choix** entre (a) vérification directe sur son matériel ou (b) traitement informatique effectué par lui-même pour l'administration.
- **Localisation des données** (TEXTE OFFICIEL, CGI art. 640 « Stockage des données informatiques ») : factures émises/reçues **stockées sur le territoire sénégalais** et présentables à la première demande.
- **Droit de communication** (art. 571), **avis de vérification** obligatoire sous peine de nullité, accompagné de la **charte des droits et obligations du contribuable vérifié** ; **vérification de comptabilité = examen contradictoire** couvrant l'ensemble de la situation fiscale (art. 569-585).
- **Sanctions** (art. 611) : manquements verbalisables dont « défaut de comptabilité régulière », « absence de comptabilité », « mauvaise tenue, non tenue ou destruction d'un document comptable », « mention d'un faux NINEA », « rejet de comptabilité irrégulière ou non probante ».

**PRATIQUE RÉELLE** : pas de « portail FEC » public vérifiable ; en pratique le contrôle part des documents remis (états + TAF + pièces) et de l'option §art. 574-576. Détails terrain (remise effective de fichiers, format utilisé) : **NON VÉRIFIÉ — à confirmer auprès des praticiens ODEC CAB / DGI**. Point de comparaison utile pour le pack : la Guinée a un FEC explicite dans son précis fiscal (https://dgi.gov.gn/wp-content/uploads/2026/04/Guinee-Precis-fiscal-2026.04.10-VF.docx) — pas transposable au Sénégal.

---

## 3. AUSCGIE — formes de sociétés au Sénégal

### 3.1 Cadre — TEXTE OFFICIEL

- **AUSCGIE révisé** : adopté le **30 janvier 2014** à Ouagadougou, publié au J.O. OHADA le 4 février 2014, **en vigueur le 5 mai 2014** (90 jours après publication — disposition finale du texte, vérifiée). Texte intégral utilisé : https://www.wto.org/english/thewto_e/acc_e/com_e/WTACCCOM19_LEG2.pdf (édition OHADA.com/droit-afrique).
- **La SAS est bien une création de la révision de 2014** (« le nouvel Acte uniforme innove en consacrant la société par actions simplifiée (SAS) », Cairn/Code vert OHADA : https://droit.cairn.info/code-vert-ohada-2025--9782913556706-page-499 ; notice OHADA.com : https://www.ohada.com/uploads/actualite/2123/consecration-sas-ausgie-revise.pdf). Avant 2014 : pas de SAS en droit OHADA.
- **Formes prévues par l'acte** (art. 5-6 et livres) : SNC, SCS, SCA, **SARL (dont SUARL unipersonnelle)**, **SA (dont SAU)**, **SAS (dont SASU)**, société en participation (art. 114), GIE. La **société civile** relève du droit national (COCC sénégalais — guide APIX). Coopératives : AUSCOOP distinct.
- **Pratique réelle mesurée** (SOURCE OFFICIELLE APIX — statistiques RCCM/BCE, immatriculations annuelles) : https://investinsenegal.sn/services/creation-dentreprise/
  - SARL+SUARL 2025 : **6 245** (dont SUARL 2 522) ; **SAS 548 + SASU 463 en 2025** (en hausse continue : SAS 346 en 2019 → 548 en 2025 ; SASU 53 → 463) ; SA 90 ; SAU 215 ; GIE 949 ; entreprises individuelles 13 789. La SAS est devenue la 3e forme sociétaire au Sénégal, devant la SA.

### 3.2 SARL / SUARL — TEXTE OFFICIEL (articles vérifiés dans le texte intégral)

- **Associés** : 1 minimum (SUARL) ; **capital** : art. 311 — « Sauf dispositions nationales contraires, le capital social doit être **d'un million (1.000.000) FCFA au moins** », parts sociales égales de **5 000 FCFA nominal minimum**.
  - **Tension documentée** : le guide APIX (officiel, réédité 2026) affiche « pas de capital minimum exigé » pour la SARL/SUARL et la DB2020 mesure un capital libéré minimum de 25 000 FCFA. Une « disposition nationale » sénégalaise éventuelle dérogeant à l'art. 311 : **NON VÉRIFIÉ — à confirmer** (à trancher avant tout conseil).
- **Libération** : art. 311-1 — apports en numéraire libérés **d'au moins ½** à la souscription, solde **dans les 2 ans** de l'immatriculation RCCM ; apports en nature **libérés intégralement** et évalués par **commissaire aux apports si apport > 5 M FCFA** (seuil SARL ; obligatoire quel que soit le montant pour la SA — SOURCE OFFICIELLE guide APIX).
- **Dépôt des fonds** : art. 313 (banque/établissement agréé/notaire, compte « société en formation ») ; **immatriculation au RCCM dans les 6 mois** du premier dépôt (texte vérifié).
- **Gérance** : gérant associé ou non, nommé par les statuts ou par les associés ; révocation à la majorité absolue (art. 349).
- **CAC obligatoire** : **art. 376** — SARL remplissant **2 des 3 critères** à la clôture : **total bilan > 125 M FCFA ; CA annuel > 250 M FCFA ; effectif permanent > 50** → au moins 1 CAC ; obligation levée si 2 critères non remplis pendant les 2 exercices précédant l'expiration du mandat ; nomination judiciaire possible à la demande d'associés détenant ≥ 1/10 du capital.
- **AG** : AGO annuelle **dans les 6 mois** de la clôture (art. 348) ; documents communiqués **15 jours** avant l'AG ; décisions ordinaires à la **majorité de plus de la moitié du capital**, 2e convocation à la majorité des votes émis (art. 349) ; **réserve légale 1/10** du bénéfice jusqu'à 1/5 du capital (art. 346) ; abus de majorité/minorité sanctionnés (art. 130-131).

### 3.3 SAS / SASU — TEXTE OFFICIEL (Livre 4-2, art. 853-1 s.)

- **Définition** (art. 853-1) : société par un ou plusieurs associés, **statuts prévoyant librement l'organisation et le fonctionnement**, responsabilité limitée aux apports, droits représentés par actions. SASU = SAS unipersonnelle (art. 853-2).
- **Capital** (art. 853-5) : **montant librement fixé par les statuts** ; actions d'apport en industrie possibles.
- **Interdictions/réserves** : **pas d'appel public à l'épargne** (art. 853-4) ; décisions réservées obligatoirement à la collectivité des associés pour : augmentation/amortissement/réduction de capital, fusion, scission, apport partiel d'actif, dissolution, transformation, nomination de CAC (art. 853-11).
- **Dirigeants** : président (+ dirigeants statutaires) ; responsabilité des dirigeants calquée sur celle des administrateurs de SA (art. 853-10).
- **CAC obligatoire** (art. 853-13) : 2 des 3 critères identiques à la SARL (125 M / 250 M / 50), **ou** SAS **contrôlant** ou **contrôlée** au sens de l'art. 174.
- **Clauses** : agrément/inaliénabilité/préemption et prix encadrés (art. 853-17 à 853-22, modifications à l'unanimité).

### 3.4 SA / SAU — TEXTE OFFICIEL

- **Définition** (art. 385-386) : responsabilité limitée aux apports, **SAU possible** (1 actionnaire) ; dénomination « société anonyme »/« S.A. » + mode d'administration.
- **Capital** : **art. 387 : minimum 10 millions FCFA** (nominal libre, entier) ; souscription totale avant immatriculation (art. 388) ; **libération ¼ à la constitution, solde dans les 3 ans** (SOURCE OFFICIELLE guide APIX) ; **art. 824 : 100 millions FCFA** si titres cotés ou appel public à l'épargne.
- **Administration** (art. 414) : au choix des statuts — **conseil d'administration** ou **administrateur général**.
- **CAC : obligatoire dans toutes les SA** (SOURCE OFFICIELLE guide APIX ; mission CAC : art. 710-713 — opinion sur la régularité, la sincérité et l'image fidèle, vérifiée dans le texte).

### 3.5 Obligations communes — TEXTE OFFICIEL

- Approbation des comptes dans les **6 mois** ; transmission aux CAC **45 jours** avant l'AG (art. 140) ; dépôt des états au greffe (dépôt électronique possible, texte vérifié) ; **conventions réglementées** avec rapport spécial du CAC (SARL art. 355 s. / SNC art. 289-1 s. — mécanisme vérifié).
- Commissaire aux apports obligatoire pour les apports en nature en SA (tout montant) et en SARL (> 5 M) — guide APIX.

---

## 4. Création d'entreprise au Sénégal — parcours réel, coût, délais

### 4.1 Le parcours officiel pas-à-pas — SOURCE OFFICIELLE (eRegulations Sénégal = APIX + CNUCED + UEMOA, snapshot 11/09/2026)

**Créer une société locale — 7 étapes** (https://senegal.eregulations.org/procedure/48/28/l-fr/) :
1. Demande des actes notariés + dépôt du capital (notaire)
2. Signature des statuts devant notaire
3. Demande d'enregistrement de la société **par le notaire** (via plateforme électronique « Orbus-entreprise » vers le BCE de l'APIX)
4. Retrait des documents d'enregistrement (RCCM, NINEA, déclaration d'établissement) par le notaire
5. Publication de l'**avis de création dans un journal d'annonces légales** (en ligne possible via le site du BCE — guide APIX)
6. Obtention des documents définitifs chez le notaire
7. Ouverture du compte bancaire définitif
- Bases légales citées par eRegulations : AUSCGIE art. 10, 11, 13, 97, 261, 262, **311, 313, 314, 315, 387, 390-397** ; **décret 2006-1366 du 08/12/2006 (tarif des notaires, art. 131)** ; CGI art. 490-492 ; arrêté 30/03/2009 (annonces légales) ; **décret n° 95-364 (création du NINEA/répertoire national)** ; **loi n° 2005-26 (modernisation des procédures administratives applicables aux investissements)**.

**Commerçant individuel — 5 étapes** (https://senegal.eregulations.org/procedure/33/16/l-fr/) : certificat de domicile (chef de quartier) → certificat de résidence (préfecture) → dépôt du dossier à l'APIX → achat de timbres fiscaux (DGID) → retrait du RCCM personne physique. (+ « carte commerçant », procédure dédiée : https://senegal.eregulations.org/procedure/105/65/l-fr/)

**Documents SARL/SA** (SOURCE OFFICIELLE guide APIX) : déclaration sur l'honneur du gérant ou casier judiciaire < 3 mois ; casier du pays d'origine pour les étrangers (< 3 mois, ou délai de **75 jours** après RCCM pour le produire) ; CNI/passport des associés ; statuts + PV de constitution + déclaration de conformité établis par le notaire ; preuve du dépôt du capital.

**Post-immatriculation obligatoire** (guide APIX) : **déclaration d'existence fiscale dans les 20 jours** (confirmé par **CGI art. 633 : 20 jours**, TEXTE OFFICIEL) ; inscription CNSS ; IPRES ; IPM ; déclaration d'ouverture à l'Inspection du travail ; autorisations sectorielles éventuelles (CFPA).

### 4.2 Coûts officiels SARL — SOURCE OFFICIELLE (guide APIX, barèmes; décret 2006-1366)

| Poste | Montant |
|---|---|
| Émoluments notaire (capital 501 000 – 5 000 000 FCFA) | 70 000 FCFA |
| Droits d'enregistrement des statuts (capital ≤ 100 M) | 10 000 FCFA (1 % au-delà) |
| Immatriculation RCCM | 30 000 FCFA + timbres 2 000 + 90 FCFA par tranche de million de capital |
| Journal d'annonces légales | ≥ 23 600 FCFA |
| Timbre NINEA | 2 000 FCFA |
| Débours notaire (décret 2006) | 3 000 FCFA |
| Répertoire officiel | 2 000 FCFA |
| TVA 18 % (sur prestations) | variable |

**Total indicatif ≈ 140 000 – 160 000 FCFA** pour une SARL de capital ≤ 5 M (somme des barèmes ci-dessus + TVA sur émoluments ; à recalculer selon capital et honoraires négociés). Autres formes (guide APIX) : entreprise individuelle **10 000** (sans nom commercial) / **21 000** (avec nom commercial, dont 11 000 OAPI) ; **GIE ≈ 56 000**.

### 4.3 GUFE / guichet unique (BCE de l'APIX) — ce qu'il couvre vraiment

- **Couverture vérifiée** (SOURCE OFFICIELLE https://investinsenegal.sn/services/creation-dentreprise/) : le **Bureau de Création d'Entreprise (BCE)** de l'APIX regroupe sur site les représentants du **Ministère de la Justice, MEFP, ANSD, Ministère du Travail, OAPI** et permet : enregistrement des statuts, déclaration d'ouverture d'établissement, délivrance du **RCCM**, de l'**identifiant fiscal (NINEA)** et de la **déclaration d'existence**. La CNSS et l'IPRES y sont traitées par transmission (SOURCE : DB2020 — le coordinateur transmet par email aux deux agences voisines).
- **Délais annoncés** : « formaliser leurs activités, **en 48h** » (page officielle) ; guide APIX : « toutes les formalités hors casier judiciaire/actes notariés/dépôt de capital peuvent être effectuées **en 24 heures** » au BCE ; dépôts de dossiers **8h-11h**.
- **Historique** : guichet unique opérationnel **depuis novembre 2007** (Banque mondiale, Doing Business 2020 Sénégal : « Since November 2007, entrepreneurs can register at the one-stop shop », qui fusionnait 7 procédures en une).
- **Texte créateur du GUFE sous ce nom exact** : **NON VÉRIFIÉ — à confirmer** (non localisé pendant la session ; les sources officielles utilisées citent le décret 95-364 (NINEA), la loi 2005-26 et le dispositif BCE/APIX).
- **Mesures indépendantes** (Banque mondiale, Doing Business 2020 Sénégal, dernière édition officielle — https://archive.doingbusiness.org/en/data/exploreeconomies/senegal + profil PDF) : **4 procédures, 6 jours, coût 22,6 % du revenu par habitant, capital libéré min. 25 000 FCFA** pour une SARL à Dakar ; frais : 25 000 (enregistrement statuts) + 30 000 (greffe) + 90/million.
- Délais **réels** de terrain (attentes notaire, casier judiciaire, annonces légales) : guides/forums cabinets **NON VÉRIFIÉS** cette session (moteurs indisponibles) — à documenter par entretiens. Écart type documenté : entre « 24 h au guichet » (officiel) et « ~1 semaine tout compris » (DB2020).

### 4.4 Régimes dérogatoires et appuis

- **APIX S.A.** : agence nationale de promotion des investissements ; bureaux régionaux vérifiés : Dakar, Saint-Louis, Touba, Kaolack, Tambacounda, Saly (guide APIX). Incitations : rubrique « Incitations à l'investissement — avantages accordés aux investisseurs » (eRegulations https://senegal.eregulations.org/procedure/119/74/l-fr/) ; **zone franche industrielle** et **zones économiques** gérées via APIX (navigation officielle du site).
- **DER/FJ — Délégation générale à l'Entreprenariat Rapide des Femmes et des Jeunes** (relevé pour le cabinet) : **créée par décret n° 2017-2123 du 15 novembre 2017** (SOURCE OFFICIELLE https://www.der.sn/) ; mission : promotion de l'auto-emploi des femmes et des jeunes, accompagnement technique, **mobilisation de ressources et financement** de projets, renforcement des capacités, suivi-évaluation. **+200 000 bénéficiaires directs** (site officiel) ; octobre 2026 : 2e tournée nationale, **1,557 milliard FCFA mobilisés** (site officiel, actualité 26/10/2026). Le dispositif figure encore dans l'organisation gouvernementale 2025 (J.O. n° 7856 du 08/10/2025, https://www.vie-publique.sn/docs/fca86d22-58d9-4fa6-93d0-92e03d716c7a/JO-7856-du-08-octobre-2025.pdf). Détails des produits de financement (taux, plafonds) : **NON VÉRIFIÉ — à confirmer** (décret PDF du site der.sn = document scanné non exploitable sans OCR).

---

## 5. Commerçant personne physique

- **Immatriculation** : RCCM personne physique au guichet APIX (procédure 5 étapes ci-dessus) ; **carte commerçant** distincte (eRegulations procédure 105). L'immatriculation au RCCM est une obligation AUDCG pour les commerçants — **articles AUDCG exacts : NON VÉRIFIÉS cette session** (page ohada.org AUDCG : https://www.ohada.org/droit-commercial-general/ ; dates révision AUDCG à confirmer).
- **Comptabilité** : l'AUDCIF vise expressément « les comptes personnels des entités, **personnes physiques** et morales » (TEXTE OFFICIEL ohada.org) → un commerçant personne physique tient une comptabilité SYSCOHADA ; les très petites structures relèvent du **SMT** (seuils §1.3). Livres/registres légaux AUDCG précis : **NON VÉRIFIÉ — à confirmer** (texte AUDCG non extrait).
- **Fiscalité** (TEXTE OFFICIEL CGI SN, texte 2013) :
  - **Déclaration d'existence dans les 20 jours** de l'ouverture (art. 633) ; déclaration patente dans les **30 jours** (art. 341).
  - **Régimes** : réel (normal/simplifié) ou **contribution globale unique (CGU)** — la limite d'éligibilité exige un CA resté sous le seuil **pendant 3 exercices consécutifs** (art. 253 zone, texte vérifié) ; guide APIX : CGU jusqu'à **50 M FCFA de CA** (services et commerce) avec option IS.
  - **Impôt minimum forfaitaire (IMF)** : 0,5 % du CA, **plafond 5 000 000 FCFA confirmé au CGI art. 40** ; plancher **min 500 000 FCFA annoncé par le guide APIX uniquement — NON VÉRIFIÉ au texte (art. 40 ne contient aucun plancher chiffré ; divergence APIX vs CGI à trancher au registre de sources)**. Barème à recalculer par millésime de loi de finances.
  - **Sanctions** : absence/défaut de comptabilité verbalisables (art. 611) ; **NINEA obligatoire** sur les documents (faux NINEA sanctionné, art. 611 ; mentions NINEA exigées sur factures et paiements, art. 166 zone TVA/paiements, texte vérifié).
- **« Taxe sur le plateau unique »** : **NON VÉRIFIÉ — à confirmer**. Aucune occurrence trouvée dans le texte CGI 2013 ni dans les sources officielles accessibles ; l'existence/assiette d'une telle taxe (présence et régimes : à trancher sur le CGI consolidé courant et les lois de finances récentes — impots.gouv.sn inaccessible depuis cet environnement).

---

## 6. Commissaire aux comptes (CAC)

- **Seuils de nomination obligatoire — TEXTE OFFICIEL AUSCGIE (articles vérifiés dans le texte intégral)** :
  - **SARL art. 376** et **SAS art. 853-13** : 2 des 3 critères : **total bilan > 125 000 000 FCFA ; CA annuel > 250 000 000 FCFA ; effectif permanent > 50** (+ SAS contrôlée/contrôlante).
  - **SNC art. 289-1** : 2 des 3 : **bilan > 250 M ; CA > 500 M ; effectif > 50**.
  - **SA : CAC toujours obligatoire** (guide APIX ; mission définie art. 710-713 : opinion « réguliers et sincères / image fidèle »).
  - **Réponse à la question posée** : ces seuils sont **dans l'acte OHADA lui-même** (pas besoin d'un « décret SN » pour les SARL/SA/SAS ordinaires). Un décret sénégalais spécifique fixant d'autres seuils : **NON VÉRIFIÉ — à confirmer** (aucune trace trouvée).
  - Basculle inverse prévue par le texte : obligation levée si les 2 critères ne sont plus remplis **pendant les 2 exercices** précédant l'expiration du mandat.
- **Mission et rapport** : opinion sur régularité/sincérité/image fidèle (art. 710) ; mention des irrégularités et infractions (art. 711 zone) ; CAC obligatoirement convoqué aux assemblées (art. 721).
- **Profession et ordre** : l'AUSCGIE renvoie expressément à un « **texte particulier réglementant cette profession** » pour pouvoirs/obligations/responsabilité/rémunération du CAC (**art. 381**, TEXTE OFFICIEL). Au Sénégal, l'ordre professionnel est désigné dans le contexte du pack comme **ODEC CAB SN** (Ordre des Experts-Comptables et Comptables Agréés du Sénégal) ; **site officiel : NON VÉRIFIÉ — à confirmer** (domaines `odecabsn.org/.com`, `odecsn.org` : NXDOMAIN au 02/12/2026 ; historique de l'ordre et nombre d'inscrits : NON VÉRIFIÉS).
- **Normes d'audit** : normes « NPC OHADA » citées dans le pack : **NON VÉRIFIÉES — à confirmer** (aucun référentiel OHADA d'audit légal trouvé en ligne pendant la session ; la pratique du commissariat s'appuie sur l'AUSCGIE + standards internationaux ; l'ERSUMA forme à l'audit, signe d'un corpus professionnel — https://www.ohada.org/?s=audit). À documenter auprès de l'ordre et de la CCJA/CNC-OHADA (bibliothèque CNC-OHADA : https://biblio.ohada.org/index.php?lvl=section_see&location=9).
- **PRATIQUE RÉELLE** : le guide APIX lui-même marque « Pas obligatoire* » pour la SARL avec note de bas de page rappelant l'art. 376 — indice que la confusion sur les seuils est courante y compris côté administration/guichets. Taux de conformité effectif (SARL au-dessus des seuils sans CAC) : **NON VÉRIFIÉ — à confirmer** (aucun chiffre public trouvé).

---

## 7. Copropriété / syndic au Sénégal

- **Texte de base** : **Loi n° 88-04 fixant le statut de la copropriété des immeubles bâtis** (Sénégal). Référence vérifiée par le catalogue legi.sn (https://legi.sn/legislation/5243_1780239505556_iqan7v — site derrière Cloudflare, contenu intégral inaccessible pendant la session). Date précise d'adoption et articles : **NON VÉRIFIÉS — à confirmer** (J.O. 1988 à extraire).
- **Texte complémentaire — TEXTE OFFICIEL vérifié mot à mot** : **Loi n° 2009-23 du 8 juillet 2009 portant code de la construction (partie législative)** — texte intégral téléchargé (primature.sn) ; extraits :
  - **Art. L66-L67** : sociétés de construction/acquisition d'immeubles à diviser ; état descriptif de division ; règlement « établi en conformité de la loi relative à la copropriété des immeubles bâtis ».
  - **Art. L156** : « l'activité de **syndic de copropriété ne peut être exercée à titre professionnel** que par les personnes physiques ou morales titulaires d'une **carte professionnelle**… intitulée « **Carte de syndic de copropriété professionnel** » ». Conditions : **1° aptitude professionnelle ; 2° garantie financière** affectée au remboursement des fonds déposés ; **3° assurance RC professionnelle** ; 4° absence d'incapacités.
  - **Art. L157-L158** : incapacités (condamnations, faillite personnelle, radiation des listes d'administrateurs/mandataires judiciaires, interdictions professionnelles).
  - **Art. L159** : sanctions pénales — **6 mois à 2 ans d'emprisonnement et 1 à 5 millions FCFA d'amende** pour exercice sans carte ; applicable aussi aux étrangers (L160) ; **décrets d'application « en tant que de besoin »** (L161).
  - Source : https://primature.sn/sites/default/files/2021-11/Loi%20n%C2%B0%202009-23%20du%208%20juillet%202009%20portant%20code%20de%20la%20construction%20%28Partie%20le%CC%81gislative%29.pdf
- **Comparaison utile au pack syndic (France)** : le droit SN **n'a pas d'équivalent vérifié** des majorités art. 24/25/26 de la loi de 1965 ni du contrat type de syndic ; cœur du régime = loi 88-04 (statut de la copropriété) + régime de la carte professionnelle (2009). Détails majorités/AG copropriété : **NON VÉRIFIÉ — à confirmer** (texte loi 88-04 inaccessible).
- **État de la pratique** (copropriétés à Dakar, syndics professionnels) : **NON VÉRIFIÉ — à confirmer** cette session (presse/annuaires inaccessibles). Point de départ documenté : la carte de syndic professionnel est exigée depuis la loi de 2009 ; les décrets d'application (liste des autorités délivrant la carte, garantie financière chiffrée) restent à identifier.

---

## 8. Données machine-lisables (GitHub + ohada.org)

### 8.1 Datasets « SYSCOHADA / plan comptable OHADA » sur GitHub (recherche API GitHub du 02/12/2026 — 101 dépôts pour « SYSCOHADA », 10 pour « plan comptable ohada »)

| Dépôt | Contenu | Langue/format | Licence | Étoiles |
|---|---|---|---|---|
| https://github.com/Dahkenangnon/ohadakit | « OHADA/SYSCOHADA accounting chart of accounts » — **plan complet par classe** (1 357 comptes comptés) | TypeScript (données structurées exportables) | **Apache-2.0** | 4 |
| https://github.com/merditshikangala43-alt/Syscohada- | « Plan comptable SYSCOHADA révisé en données ouvertes + outils TVA RDC » — `data/plan_comptable.csv` (84 racines/classes principales) | Python + **CSV** | **MIT** | 0 |
| https://github.com/arnoldkouya/syscohada-skill | « Skill agents IA dédié comptabilité SYSCOHADA : plan comptable complet, imputation » | Python + markdown | **MIT** | 0 |
| https://github.com/arnoldkouya/plan-comptable-syscohada | « Bibliothèque PHP complète du Plan Comptable SYSCOHADA » | PHP | **MIT** | 1 |
| https://github.com/tsalach-ventures/syscohada-assistant | « Plugin Claude : assistant comptable SYSCOHADA révisé, 17 États » | plugin | **MIT** | 0 |
| https://github.com/cameroun/l10n_cm_syscohada | « Plan comptable OHADA dans Odoo 8.0 » | Python/Odoo | **GPL-2.0** | 2 |
| https://github.com/enaribe/syscohada-pro, Achaz91/syscohada-api, ericzile/Syscohada, supermalang/plan-comptable-ohada-2016, etc. | divers (APIs, backups, cours) | variés | **la plupart SANS licence** | ≤1 |

**Recommandation pour le pack** : partir de `ohadakit` (Apache-2.0, plan le plus complet, structuré par classe) et/ou `merditshikangala43-alt/Syscohada-` (MIT, CSV) ; vérifier le rattachement de chaque compte à la nomenclature officielle du Manuel avant réimport (aucun dataset ne cite sa source OHADA — à tracer dans `sources.json` à la manière du pack). Licences absentes = ne pas réutiliser sans autorisation.

### 8.2 ohada.org — actes uniformes téléchargeables librement ?

**OUI** (vérifié) :
- Portail « Actes uniformes » : chaque acte a une page officielle avec « **Consultation en ligne** » et « **Téléchargement** » (PDF) — https://www.ohada.org/actes-uniformes/
- **Bibliothèque numérique officielle biblio.ohada.org** : notice AUDCIF id=4847 avec lien de téléchargement (http://biblio.ohada.org/pmb/opac_css/index.php?lvl=notice_display&id=4847) ; sections dédiées (Actes uniformes, J.O. OHADA id=1881, jurisprudence CCJA, publications ERSUMA, bibliothèque **CNC-OHADA**).
- Miroirs libres fiables pour le texte intégral : WTO (accès d'adhésion, AUSCGIE 209 p. : https://www.wto.org/english/thewto_e/acc_e/com_e/WTACCCOM19_LEG2.pdf) et OHADA.com (Guide d'application SYSCOHADA : https://www.ohada.com/uploads/actualite/3504/Guide-d-application-du-SYSCOHADA.pdf).
- **Manques** : le **Manuel SYSCOHADA révisé complet** (nomenclature p. 1083 + états fiscaux TAF) n'a pas été trouvé en PDF officiel en ligne — à acquérir (papier/éditeur) pour le pack.

---

## 9. PRATIQUE RÉELLE — création d'une SARL au Sénégal : coût total, délais, erreurs

### 9.1 Coût total réel (consolidé des sources officielles)

- Barèmes officiels (§4.2) : **≈ 140 000 – 160 000 FCFA** tout compris pour une SARL à capital ≤ 5 M via notaire + BCE, **hors** capital et hors prestations facultatives (rédaction par avocat, comptable, domiciliation).
- Cohérence croisée : DB2020 mesure un coût de 130 000 FCFA de frais notariaux pour un capital de 5-8 M + 25 000/30 000/90-tranche côté greffe/enregistrement ; guide APIX affiche des émoluments de 70 000 pour capital 501 k-5 M (décret 2006-1366 art. 131 — tarif réglementé).
- Aucun « frais officieux » documenté dans les sources accessibles cette session : **pratique de terrain à confirmer** (forums inaccessibles).

### 9.2 Délais : annoncés vs mesurés

| Source | Délai |
|---|---|
| Page officielle APIX (BCE) | **48 h** promis |
| Guide APIX (formalités au guichet, hors notaire/capital/casier) | **24 h** |
| Banque mondiale DB2020 (SARL, Dakar, mesure indépendante) | **6 jours** (4 procédures) |
| Détail eRegulations | notaire : actes + signature + enregistrement + retrait (3 visites) ; JAL ; banque |

Lecture réaliste : **quelques jours à ~2 semaines** tout compris selon le notaire et la disponibilité du casier judiciaire ; la chaîne post-création (déclaration d'existence ≤ 20 j, CNSS/IPRES/IPM) continue après l'immatriculation. Délais « semaines » documentés par des témoignages : **NON VÉRIFIÉ** cette session.

### 9.3 Points de friction / erreurs courantes (toutes documentées dans les sources officielles ci-dessus)

1. **Oublier la déclaration d'existence fiscale** (20 jours, CGI art. 633) → sanctions (art. 611) ; le NINEA doit figurer sur factures/documents.
2. **Casier judiciaire** : étrangers — déclaration sur l'honneur possible à la création mais production obligatoire du casier du pays d'origine **dans les 75 jours** (guide APIX).
3. **Dénomination** : vérification de disponibilité au tribunal (DB2020 procédure 2) + protection du nom commercial à l'**OAPI** (frais dédiés, guide APIX).
4. **Apports en nature** : évaluation par **commissaire aux apports obligatoire** (SARL > 5 M ; SA tout montant) — négligence = risque de nullité/regularisation coûteuse.
5. **Libération du capital** : SARL ½ minimum à la souscription, **solde dans 2 ans** (art. 311-1) ; le compte « société en formation » n'est débloqué qu'après RCCM (guide APIX) — prévoir la trésorerie de démarrage.
6. **Annonces légales** : obligatoires (≥ 23 600 FCFA ; arrêté 2009) — oublis fréquents chez les créations « rapides ».
7. **Capacité du guichet** : dépôt des dossiers **entre 8h et 11h** seulement (guide APIX) ; CNSS/IPRES non présentes physiquement au guichet (traitées par transmission — DB2020).
8. **Post-création** : CNSS/IPRES/IPM/Inspection du travail à ne pas omettre ; autorisations sectorielles (liste CFPA).
9. **Tenue comptable dès le début** : rejet de comptabilité et amendes si absence/défaut (CGI art. 611) ; stockage local des données (art. 640).
10. **CAC** : surveiller les seuils art. 376 (125 M / 250 M / 50) — désignation à programmer AVANT l'AGO d'approbation dès que 2 critères sont atteints.

---

## 10. Synthèse des « NON VÉRIFIÉ — à confirmer »

1. **Nombre officiel exact de comptes** du PCGO révisé (extraire la nomenclature du Manuel SYSCOHADA révisé ; proxy open-source mesuré : ≈1 357).
2. **TAF1-TAF7** : liste officielle et contenu des 7 tableaux fiscaux (Manuel SYSCOHADA révisé / formulaires DGI).
3. **Décision ministérielle fixant les normes des « fichiers des écritures comptables »** (CGI art. 641 II — renvoi à l'art. 635) — format type FEC : état général/état détaillé, structure, support.
4. **Disposition nationale sénégalaise** éventuelle sur le capital minimum SARL (tension art. 311 « 1 M » vs guide APIX « aucun »).
5. **Texte créateur du GUFE** sous ce nom (loi/décret, date) ; texte consolidé du CGI courant (impots.gouv.sn — inaccessible depuis l'environnement).
6. **ODEC CAB SN** : site officiel, textes régissant l'ordre, nombre d'inscrits ; **normes d'audit « NPC OHADA »** : existence et contenu.
7. **Loi n° 88-04** : date précise d'adoption et contenu des majorités/AG (J.O. 1988) ; décrets d'application de la carte de syndic (loi 2009-23 L161).
8. **« Taxe sur le plateau unique »** : existence, article CGI, assiette.
9. **Pratique de terrain** : délais réels de terrain (témoignages), taux de présence effective des CAC au-dessus des seuils, prix réels pratiqués par les notaires, syndics professionnels en activité à Dakar.

---

## Sources principales (toutes consultées le 02/12/2026)

**TEXTE OFFICIEL**
- AUSCGIE révisé (30/01/2014) — texte intégral 209 p. : https://www.wto.org/english/thewto_e/acc_e/com_e/WTACCCOM19_LEG2.pdf
- AUDCIF (26/01/2017) + SYSCOHADA révisé — texte intégral : https://www.msg-innov.online/gallery/ACTE%20UNIFORME%20SYSCOHADA%20REVISE.pdf et page officielle : https://www.ohada.org/acte-uniforme-relatif-au-droit-comptable-et-a-linformation-financiere-audcif/
- CGI Sénégal (loi 2013-08, texte intégral 715 k car.) : https://a-tla.org/sites/default/files/2025-11/Code-Ge%CC%81ne%CC%81ral-des-Impo%CC%82ts%20-%20Senegal.pdf
- Loi n° 2009-23 du 08/07/2009 (code de la construction, partie législative) : https://primature.sn/sites/default/files/2021-11/Loi%20n%C2%B0%202009-23%20du%208%20juillet%202009%20portant%20code%20de%20la%20construction%20%28Partie%20le%CC%81gislative%29.pdf
- Actes uniformes OHADA (portail + téléchargements) : https://www.ohada.org/actes-uniformes/ ; biblio : http://biblio.ohada.org/pmb/opac_css/index.php?lvl=notice_display&id=4847

**SOURCES OFFICIELLES SÉNÉGAL**
- APIX — création d'entreprise (stats RCCM 2019-2025, BCE, 48h) : https://investinsenegal.sn/services/creation-dentreprise/
- Guide du créateur d'entreprise APIX (barèmes, documents) : https://investinsenegal.sn/wp-content/uploads/2026/10/guide-apix-du-createur-dentreprise-v2026.pdf (réédition 2026 d'un guide daté 2018 — Réf. O2/BCE/EN02)
- eRegulations Sénégal (APIX/CNUCED/UEMOA, snapshot 11/09/2026) : https://senegal.eregulations.org/ (procédures société : /procedure/48/28/l-fr/, commerçant : /procedure/33/16/l-fr/, carte commerçant : /procedure/105/65/l-fr/, bases légales : /Laws/l-fr/)
- DER/FJ : https://www.der.sn/ (décret n° 2017-2123 du 15/11/2017) ; J.O. n° 7856 du 08/10/2025 : https://www.vie-publique.sn/docs/fca86d22-58d9-4fa6-93d0-92e03d716c7a/JO-7856-du-08-octobre-2025.pdf
- Banque mondiale — Doing Business 2020 Sénégal (archive officielle) : https://archive.doingbusiness.org/en/data/exploreeconomies/senegal + profil PDF https://archive.doingbusiness.org/content/dam/doingBusiness/country/s/senegal/SEN.pdf
- legi.sn — catalogue loi 88-04 : https://legi.sn/legislation/5243_1780239505556_iqan7v (contenu bloqué Cloudflare)

**SOURCES SECONDAIRES**
- Guide d'application du SYSCOHADA révisé (OHADA.com/UNIDA) : https://www.ohada.com/uploads/actualite/3504/Guide-d-application-du-SYSCOHADA.pdf
- Finaia — guide SYSCOHADA (2 systèmes, TFT remplace TAFIRE, 9 principes) : https://www.finaia.co/guide-ohada/syscohada et https://www.finaia.co/guide-ohada/plan-comptable
- Consécration de la SAS par l'AUSCGIE révisé : https://www.ohada.com/uploads/actualite/2123/consecration-sas-ausgie-revise.pdf ; Cairn (Code vert OHADA 2025) : https://droit.cairn.info/code-vert-ohada-2025--9782913556706-page-499
- SYCEBUNOL (projet ONEC, cabinet KOF Sénégal) : https://kof-experts.sn/wp-content/uploads/2024/04/SYSTEME-COMPTABLE-DES-ENTITES-A-BUT-NON-LUCRATIF-SYCEBUNOL-PROJET-ONEC.pdf
- Précis fiscal Guinée (comparaison FEC hors Sénégal) : https://dgi.gov.gn/wp-content/uploads/2026/04/Guinee-Precis-fiscal-2026.04.10-VF.docx
- GitHub (API, 02/12/2026) : https://github.com/Dahkenangnon/ohadakit (Apache-2.0) ; https://github.com/merditshikangala43-alt/Syscohada- (MIT) ; https://github.com/arnoldkouya/syscohada-skill (MIT) ; https://github.com/arnoldkouya/plan-comptable-syscohada (MIT) ; https://github.com/tsalach-ventures/syscohada-assistant (MIT) ; https://github.com/cameroun/l10n_cm_syscohada (GPL-2.0)
