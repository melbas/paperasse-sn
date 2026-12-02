# Parcours de création d'entreprise au Sénégal — référence détaillée

**Skill : `creation-entreprise-sn` · Source locale : `recherche/B-comptabilite-ohada-sn.md` §4-§5 (audit 02/12/2026) · FCFA · Année 2026.**
Rappel : chaque valeur garde son tag `[TEXTE]` / `[PRATIQUE]` / `[NON VÉRIFIÉ]` et sa source. Rien ici n'est inventé ; ce qui manque est dit manquant.

---

## 1. Société commerciale — parcours officiel en 7 étapes [PRATIQUE]

Source : **eRegulations Sénégal** (APIX + CNUCED + UEMOA), snapshot 11/09/2026 — https://senegal.eregulations.org/procedure/48/28/l-fr/

1. **Demande des actes notariés + dépôt du capital** (notaire ; compte « société en formation », art. 313 AUSCGIE).
2. **Signature des statuts devant notaire.**
3. **Demande d'enregistrement de la société par le notaire** — via la plateforme électronique **« Orbus-entreprise »** vers le **BCE (Bureau de Création d'Entreprise) de l'APIX**.
4. **Retrait des documents d'enregistrement par le notaire** : RCCM, **NINEA**, déclaration d'établissement.
5. **Publication de l'avis de création dans un journal d'annonces légales** (en ligne possible via le site du BCE — guide APIX).
6. **Retrait des documents définitifs chez le notaire.**
7. **Ouverture du compte bancaire définitif.**

**Le guichet unique (BCE de l'APIX) couvre vraiment** `[PRATIQUE]` : enregistrement des statuts, déclaration d'ouverture d'établissement, RCCM, NINEA, déclaration d'existence — avec sur site les représentants du **Ministère de la Justice, MEFP, ANSD, Ministère du Travail, OAPI** (investinsenegal.sn/services/creation-dentreprise/). **La CNSS et l'IPRES n'y sont que transmises** (email du coordinateur aux deux agences voisines — DB2020), pas traitées sur place. Guichet unique opérationnel **depuis novembre 2007** (fusion de 7 procédures en une — DB2020). Texte créateur du « GUFE » sous ce nom exact : **[NON VÉRIFIÉ — à confirmer]**.

**Bases légales citées par eRegulations** `[PRATIQUE]` : AUSCGIE art. 10, 11, 13, 97, 261, 262, **311, 313, 314, 315, 387, 390-397** ; **décret 2006-1366 du 08/12/2006** (tarif des notaires, art. 131) ; **CGI art. 490-492** ; arrêté du 30/03/2009 (annonces légales) ; **décret n° 95-364** (création du NINEA/répertoire national) ; **loi n° 2005-26** (modernisation des procédures applicables aux investissements).

### Documents SARL/SA [PRATIQUE — guide APIX]

- Déclaration sur l'honneur du gérant **ou** casier judiciaire **< 3 mois** ;
- **Étrangers** : casier judiciaire du pays d'origine < 3 mois — sinon délai de production **75 jours** après le RCCM ;
- CNI/passeport des associés ;
- Statuts + PV de constitution + déclaration de conformité, établis par le notaire ;
- Preuve du dépôt du capital.

Justificatifs d'état civil éventuels (acte de naissance < 3 mois, acte de notoriété…) : voir le skill `famille-immobilier` / source `C-famille-immobilier-sn.md` §1.1 — les délais réels des mairies y sont marqués **[NON VÉRIFIÉ]**.

---

## 2. Commerçant personne physique — 5 étapes [PRATIQUE]

Source : eRegulations https://senegal.eregulations.org/procedure/33/16/l-fr/

1. Certificat de domicile (chef de quartier) ;
2. Certificat de résidence (préfecture) ;
3. Dépôt du dossier à l'APIX ;
4. Achat de timbres fiscaux (DGID) ;
5. Retrait du RCCM personne physique.

(+ « carte commerçant », procédure distincte : https://senegal.eregulations.org/procedure/105/65/l-fr/)

Coûts : **10 000** (sans nom commercial) / **21 000** (avec nom commercial, dont 11 000 OAPI) `[PRATIQUE]` — guide APIX. Détail dans `data/couts-officiels.json`.

---

## 3. Délais : annoncés ≠ mesurés ≠ réels — jamais de promesse

| Valeur | Nature | Source | Tag |
|---|---|---|---|
| « **48 h** » pour formaliser ses activités | Annoncé — page officielle du guichet | investinsenegal.sn (BCE/APIX) | `[PRATIQUE]` |
| « **24 heures** » au BCE | Annoncé — toutes les formalités **hors** casier judiciaire, actes notariés et dépôt de capital | guide APIX v2026 | `[PRATIQUE]` |
| **6 jours**, 4 procédures, coût 22,6 % du revenu par habitant, capital libéré min. 25 000 | Mesuré — SARL à Dakar, dernière édition officielle (2020) | Banque mondiale, Doing Business 2020 | `[PRATIQUE]` |
| « **quelques jours à ~2 semaines** » | Fourchette de témoignages — **aucune source datée** ; attentes notaire, casier judiciaire, JAL non mesurées récemment | registre pack, hypothèses de cadrage | `[NON VÉRIFIÉ]` |

**Règle de comportement** (registre pack — hypothèses de cadrage) : **aucune promesse de délai réel sans source locale datée.** « 48 h » = annoncé (guichet) ; 6 jours = mesuré (DB2020, donc daté 2020) ; la fourchette réelle de terrain est `[NON VÉRIFIÉ]` — à documenter par entretiens/observations locales avant toute affirmation. Dépôts de dossiers au BCE limités à la fenêtre **8h-11h** `[PRATIQUE]` (guide APIX) : un dossier déposé après 11h part le lendemain.

---

## 4. Les 10 frictions documentées

| # | Friction | Détail | Source | Tag |
|---|---|---|---|---|
| 1 | **Fenêtre de dépôt 8h-11h** | Dossiers déposés au BCE uniquement le matin ; après 11h, report au jour suivant | guide APIX v2026 | `[PRATIQUE]` |
| 2 | **CNSS/IPRES hors guichet** | Transmission par email par le coordinateur du BCE aux deux agences voisines — immatriculation sociale non délivrée sur place, suivi séparé | DB2020 (B §4.3) | `[PRATIQUE]` |
| 3 | **Capital SUARL/SARL divergent** | AUSCGIE art. 311 : 1 M FCFA (« sauf dispositions nationales contraires ») vs guide APIX : « pas de capital minimum exigé » vs DB2020 : libéré min. 25 000 | B §3.2 ; registre #4 | `[TEXTE]` vs `[PRATIQUE]` |
| 4 | **Notaire réel vs officiel** | Émoluments tarifés (70 000 pour capital 501 k–5 M) mais débours, honoraires négociés et TVA rendent le total réel variable — lien officiel du décret 2006-1366 en 404 | registre #7 ; B §4.2 | `[PRATIQUE]` |
| 5 | **« 24 h » ne couvre pas tout** | Le délai annoncé du guide APIX **exclut** casier judiciaire, actes notariés et dépôt de capital | guide APIX v2026 | `[PRATIQUE]` |
| 6 | **Casier judiciaire des étrangers** | < 3 mois du pays d'origine exigé au dépôt, sinon délai de production de **75 jours** après RCCM — friction majeure pour les non-résidents | guide APIX v2026 | `[PRATIQUE]` |
| 7 | **48 h annoncés vs 6 jours mesurés** | Écart officiel/mesure indépendante : page officielle « en 48h » vs DB2020 « 4 procédures, 6 jours » (et mesure datée de 2020) | B §4.3 | `[PRATIQUE]` |
| 8 | **Annonces légales séparées** | Étape distincte du parcours (étape 5), coût ≥ 23 600 selon le journal, non intégrée au forfait notaire | eRegulations étape 5 + guide APIX ; arrêté 30/03/2009 | `[PRATIQUE]` |
| 9 | **CAC « Pas obligatoire* » affiché** | Le guide APIX lui-même marque « Pas obligatoire* » pour la SARL avec note de bas de page renvoyant à l'art. 376 — la confusion sur les seuils est courante, y compris côté guichets | B §6 (pratique réelle mesurée) | `[PRATIQUE]` |
| 10 | **Délais réels de terrain non mesurés récemment** | Aucune mesure indépendante postérieure à DB2020 (2020) ; guides/forums cabinets non vérifiés lors de la recherche (moteurs indisponibles) — données locales requises | B §4.3 | `[NON VÉRIFIÉ]` |

---

## 5. Échéances post-création (à rappeler à chaque dossier)

- **Déclaration d'existence fiscale : 20 jours** — CGI art. 633 `[TEXTE]` (sociétés et personnes physiques ; guide APIX).
- **Déclaration patente : 30 jours** — CGI art. 341 `[TEXTE]`.
- **CNSS, IPRES, IPM, Inspection du travail** `[PRATIQUE]` (voir friction #2 : suivi séparé).
- **Autorisations sectorielles** éventuelles (ex. CFPA) `[PRATIQUE]`.
- **CAC** si 2 des 3 seuils (bilan > 125 M / CA > 250 M / effectif > 50) — AUSCGIE art. 376 (SARL), art. 853-13 (SAS, + contrôle art. 174) ; SNC : art. 289-1 (250 M/500 M/50) ; SA : toujours `[TEXTE]`.
- **NINEA obligatoire sur factures et paiements** — CGI art. 166 zone / sanctions art. 611 (faux NINEA verbalisable) `[TEXTE]`.
- **IMF** : 0,5 % du CA, plafond 5 M (art. 40) `[TEXTE]` ; plancher 500 k annoncé APIX **non confirmé au texte** (registre #3) `[PRATIQUE]`.

---

## 6. DER/FJ — Délégation générale à l'Entreprenariat Rapide des Femmes et des Jeunes

- **Créée par le décret n° 2017-2123 du 15 novembre 2017** `[TEXTE]` — source : site officiel der.sn.
- Mission : promotion de l'auto-emploi des femmes et des jeunes, accompagnement technique, **mobilisation de ressources et financement** de projets, renforcement des capacités, suivi-évaluation.
- **+200 000 bénéficiaires directs** `[PRATIQUE]` (site officiel) ; **octobre 2026 : 2e tournée nationale, 1,557 milliard FCFA mobilisés** `[PRATIQUE]` (actualité officielle du 26/10/2026).
- Le dispositif figure dans l'organisation gouvernementale 2025 (J.O. n° 7856 du 08/10/2025) `[PRATIQUE]`.
- **Produits de financement (taux, plafonds) : [NON VÉRIFIÉ — à confirmer]** — le décret PDF du site der.sn est un document scanné non exploitable sans OCR.

---

## 7. Contexte « choix de la forme » — immatriculations 2025 [PRATIQUE]

Source : statistiques RCCM/BCE de l'APIX (investinsenegal.sn/services/creation-dentreprise/).

SARL+SUARL **6 245** (dont SUARL **2 522**) · SAS **548** + SASU **463** (en hausse continue : SAS 346 en 2019) · SA **90** · SAU **215** · GIE **949** · entreprises individuelles **13 789**.
La **SAS est devenue la 3e forme sociétaire** au Sénégal, devant la SA.

---

## 8. Garde-fous de fin de parcours

- Sources du pack à **péremption 90 jours** (`pack/data/sources.json`) — toute valeur citée doit être re-vérifiée si le registre expire.
- Divergences à afficher en deux scénarios : registre **#3** (plancher IMF), **#4** (capital SUARL), **#7** (tarif notarial).
- LFR 2026 (décret 2026-2416, validité contestée) : **aucun calcul** sur ses paramètres — garde-fou bloquant.
- Ce pack **ne remplace pas** le notaire, l'avocat, l'expert-comptable ODEC CAB ni l'administration (`pack/DISCLAIMER.md`).
