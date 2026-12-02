# CORRECTIONS.md — Journal des corrections apportées au pack paperasse-sn (V2)

**Date : 02/12/2026 · Contexte : audit de conformité du rapport V1 et des 4 annexes de recherche, contre les textes primaires (CGI-2025.txt local, AUDCIF/AUSCGIE/code de la famille téléchargés pendant l'audit, tests HTTP/DNS réels).**
**Bilan : 0 erreur de fond sur les valeurs chiffrées · 19 corrections appliquées · 7 divergences maintenues ouvertes (non tranchables au texte).**
Audits sources : `audit/audit-A-fiscal.md`, `audit/audit-BC.md`, `audit/audit-D-coherence.md`.

---

## 1. Corrections appliquées — annexe A (fiscal)

| ID | Avant | Après | Preuve |
|---|---|---|---|
| E1 | Définitions du CA « contribution minimale » attribuées à « art. 40bis-ter » | **art. 337, 4-6** (l'art. 40bis/ter n'existe dans aucun des 3 CGI) | CGI-2025.txt l. 7965-7980 ; art. 40 fin l. 1909, art. 41 début l. 1913 |
| E2 | Régimes substitutifs CEL (télécoms 0,30 %, hydrocarbures 0,02 %) attribués à « art. 40bis-ter » | **art. 337, 8** (télécoms) et **art. 337, 9** (hydrocarbures) | CGI-2025.txt l. 7985-7992 |
| E3 | Amende facturation électronique citée « art. 671 ext. » (2 occurrences) | **art. 667, IV** (renvoi « sans préjudice » à l'art. 671) | CGI-2025.txt l. 16960-16964 |
| E5 | CGF « échéance 31 janvier » | Déclaration **avant le 1er février** (art. 79, l. 2559-2561) ; paiement fin février ou 3 versements fév/avr/juin (l. 2565-2570) ; calendrier DGID affiche 31 janvier | CGI-2025.txt + calendrier-dgid.txt l. 52-54 |
| N2 | CGU « 28 ou 29 février » | Précisé : « avant le 1er mars » au texte (art. 147, l. 3779) ; 28-29 février = formulation calendrier DGID | CGI-2025.txt l. 3779 |
| N3 | CFPB 5 % prouvé par la seule page DGID | Preuve renforcée : taux aussi à l'**art. 294 CGI** (l. 7172-7174) | CGI-2025.txt l. 7172-7174 |

## 2. Corrections appliquées — annexe B (OHADA/comptabilité)

| ID | Avant | Après | Preuve |
|---|---|---|---|
| K1 | Systèmes comptables + seuils SMT attribués à « AUDCIF art. 9 » | **art. 11** (les 2 systèmes) et **art. 13** (seuils 60/40/30 M, petites entités « sauf option ») | AUDCIF texte intégral lu pendant l'audit (audcif.pdf, 1 204 p.) |
| K2 | Citation art. 641 II non conforme (« visés à l'article 641 », « arrêté du Ministre ») | Citation restaurée : « visés à l'**article 635** », « normes fixées par **décision du ministre chargé des finances** » | Texte CGI art. 641 II lu pendant l'audit |
| — | IMF « min 500 000 / max 5 000 000 (guide APIX) » présentée sans garde-fou | Plafond 5 M confirmé CGI art. 40 ; plancher 500 k = **guide APIX uniquement, NON VÉRIFIÉ au texte** (divergence APIX vs CGI à trancher) | CGI-2025.txt l. 1895-1909 (aucun plancher) |

## 3. Corrections appliquées — annexe C (famille/immobilier)

| ID | Avant | Après | Preuve |
|---|---|---|---|
| K4 | « art. 368 al. 2 » / « art. 369 al. 2-3 » (numérotation d'alinéa précise) | Numérotation d'alinéa non confirmable sur le scan → « art. 368 (dernier alinéa de l'édition scannée) » ; articles confirmés mot à mot | Code de la famille PDF justice.sec.gouv.sn (8 190 lignes extraites) |
| K5 | « Testament 3 formes (art. 716-723) » implicite au récapitulatif | Harmonisé « art. 716 et s. » (la forme mystique est détaillée au-delà de l'art. 723) | Code de la famille : art. 716 = les 3 formes ; s. = détails |
| — | Plus-value immobilière « CGI 556-559 » vs « art. 556 à 560 » (incohérence interne) | Harmonisé **art. 556-560** partout | — |

## 4. Corrections appliquées — annexe D (écosystème)

| ID | Avant | Après | Preuve |
|---|---|---|---|
| — | « 430 fichiers » dans l'arbre du repo FR | **430 entrées = 356 fichiers + 74 dossiers** | API git/trees recomptée pendant l'audit |
| — | XAADI « possiblement en pré-lancement (liste d'attente) » | **Commercialisation active** : offres souscriptibles (« Choisir Tambali », abonnement Japandal), mention « liste d'attente » disparue ; statut à re-vérifier à chaque livraison + test concurrent avant toute affirmation comparative | curl xaadi.legal 02/12/2026 : 200, « Tambali 1 000 FCFA /mois », « liste d'attente » 0 occurrence |

## 5. Corrections appliquées — rapport V1 → V2

| # | Avant (V1) | Après (V2) | Source |
|---|---|---|---|
| 1 | « 2 647 stars / 202 forks… Auteur dominant (102/152 commits) + 9 contributeurs réels » | **102/162 commits, 18 contributeurs humains** (19 identités dont 1 bot ; 1 très dominant : 63 %) | API GitHub recomptée 02/12/2026 |
| 2 | En-tête et §7 : « 240+ sources URL vérifiées » | **~120 sources URL distinctes citées (194 mentions)** dans les annexes + 262 URLs brutes d'audit dans `_brut/` (résultats de recherche, non des sources vérifiées) | Recompte programmatique |
| 3 | « delta attendu d'un pack SN probablement supérieur au +19 % » (§2.3, §6.3) | Requalifié : **plafond d'espérance, non mesuré au Sénégal — à prouver par les évals SN** (extrapolation d'un benchmark français) | Audit « avocat méfiant » §3-1 |
| 4 | Chiffres par skill des évals FR (« notaire +3 %, contrôle fiscal −7 %, CAC +31 % ») sans référence | Source précisée : fichiers `evals/` du repo (seul l'agrégat 84 %/65 %/+19 % figure dans le README) | Badge README vérifié |
| 5 | §3.1 CGU « remplace TVA+IR+CEL+CFCE » | **remplace IR-BIC + impôt du minimum fiscal + CEL + TVA + CFCE + licence débits de boissons** (art. 134) | CGI art. 134, l. 3589-3601 |
| 6 | §3.1 CEL « échéances 31 janvier » (généralisé) | 31 janvier = **CEL-VL et CFPB** ; **échéance CEL-VA NON VÉRIFIÉE** (absente du calendrier DGID extrait) | calendrier-dgid.txt |
| 7 | §3.3 « 5 % enregistrement » sans garde-fou | Tag de divergence ajouté : 5 % (APIX 2026) vs 10 % (CGI 2013 art. 472) non tranché + LFR 2026 modifie les droits fonciers | Audit BC K3 |
| 8 | §3.3 « art. 368 al. 2 », « testament (art. 716-723) », « plus-value (art. 556) » | « art. 368 (dernier alinéa, édition scannée) », « art. 716 et s. », « art. 556-560 » | Audit BC K4-K5 |
| 9 | §3.3 « divorce : juge de paix, 10 causes (art. 166) » sans réserve | Ajout : **juridiction compétente actuelle à vérifier (réforme carte judiciaire 2024-2025)** — juge de paix = texte de 1972 | Audit D §2-11 |
| 10 | §3.0 « GUFE » cité comme acquis | Tag : texte créateur du GUFE sous ce nom exact **NON VÉRIFIÉ** | Annexe B §10 |
| 11 | §4 « ~1-2 semaines réelles » présenté comme fait | « quelques jours à ~2 semaines » — **fourchette NON VÉRIFIÉE** (témoignages) | Annexe B §9 |
| 12 | §4 XAADI « en lancement » + « ce qui manque à XAADI » non testé | « commercialisation active » + différenciation annoncée **à valider par test du concurrent** (questions pièges) | Audit D §1-11, §3-11 |
| 13 | §7 comptage NON-VÉRIFIÉS « 12 » (A) et « 9 » (B) | Précisé : 12/9 = **récapitulatifs** ; ~32/25 marquages inline (C : ~23 inline) | Recomptes audit D |
| 14 | §6.1 « journoff.gouv.sn injoignable (DNS mort) » | Formulation prudente : « DNS non résolu depuis notre point de mesure (serveur hors Sénégal) — à re-tester depuis Dakar » | Annexe A §11 (la plus prudente) |
| 15 | Absence de mention de la checklist anti-arnaque gratuite existante (Sencle) et de l'angle mort contentieux avocat | Ajoutées au chapitre profils (honnêteté concurrentielle + périmètre assumé conseil préventif) | Audit D §3-7, §3-9 |

## 6. Divergences maintenues ouvertes (non tranchables au 02/12/2026 — avec triggers)

| Divergence | Données en présence | Trigger de résolution |
|---|---|---|
| Taux d'enregistrement immobilier | 10 % (CGI 2013 art. 472) vs 5 % (APIX 2026) | CGI consolidé post-2025 accessible ; LFR 2026 modifie les droits fonciers (décret 2026-2416 à intégrer à publication JO) |
| 2e acompte IS/IR | 31 mars (calendrier DGID) vs 30 avril (art. 214) | Consigne annuelle DGID ou PDF original du calendrier (l'alignement du rang dans l'extraction texte est incertain) |
| Date LFI 2025 | 28/12/2024 (Deloitte) vs 06/01/2025 (annotations CGI DGID) | JORADP |
| Capital minimum SUARL/SARL | 1 M (AUSCGIE art. 311 « sauf dispositions nationales contraires ») vs « aucun » (guide APIX 2026) | Recherche de la disposition nationale éventuelle |
| Plancher IMF | 500 k (guide APIX) vs aucun plancher au texte (art. 40) | CGI consolidé 2026 / circulaire |
| Normes FEC (art. 641 II) | Renvoi à une décision ministérielle non localisée | Publication ou demande DGID |
| Tarif notarial (décret 2006-1366) | Lien 404 ; « 1-2 % » vient d'APIX/blogs | Texte officiel à retrouver (vie-publique.sn/JO) — **bloque tout calcul de frais notariés fiable** |

## 7. Constats confirmés (aucune correction nécessaire)

- 26/30 vérifications chiffrées de l'annexe A confirmées mot à mot au CGI-2025 local (barème IR 7 tranches, abattement 900 k, CGU, IS 30 %, IMF 0,5 %/5 M, TVA 18/10 %, précompte 372, restitution 390-393, CFCE 3 %, CEL 15/20-1 %-0,15/0,075, TAF 17/7, sanctions 665-671, contrôle 586-589/627-629/707-708).
- 29 affirmations à fort enjeu des annexes B/C confirmées sur textes primaires téléchargés pendant l'audit (AUSCGIE 209 p., AUDCIF 1 204 p., code de la famille, loi 2009-23, guide APIX).
- 20/25 vérifications web d'accessibilité confirmées (CGI-2025.pdf = 8 100 593 octets exact ; juricaf 11 580/1 323 identiques à la virgule ; ohadakit 1 357 comptes recomptés, ventilation par classe identique).
- Les 12 « NON VÉRIFIÉ » de l'annexe A restent introuvables dans les textes primaires locaux : le marquage honnête est confirmé (aucune valeur supposée à corriger).
