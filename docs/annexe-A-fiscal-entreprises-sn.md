# A — Fiscalité des entreprises au Sénégal (2026)

> **Fichier de recherche documentaire** — pack `paperasse-sn` (adaptation du repo `romainsimon/paperasse` au droit sénégalais).
> **Date de dernière vérification globale : 02/12/2026** (toutes les sources citées ont été consultées à cette date, sauf mention contraire).
> **Devise : FCFA.** **Langue : français.**

## Méthode et avertissements

- **Règle appliquée** : aucun taux, seuil ou article n'est affirmé sans source. Chaque ligne de tableau trace : paramètre → valeur → article CGI → source (URL) → date de dernière vérification.
- **Base textuelle principale** : le **CGI annoté, édition janvier 2025**, publié par la DGID elle-même (`CGI-2025.pdf` sur dgid.sn). C'est la **dernière consolidation officielle téléchargeable vérifiée en ligne au 02/12/2026**. Elle intègre la LFI 2025 (loi n° 2025-02, annotée « Loi 2025-02 du 06 janvier 2025 portant LFI 2025 » dans le texte). Elle **n'intègre pas** la LF 2026 ni la LFR 2026 (voir section 11 — édition 2026 du CGI non trouvée en ligne au 02/12/2026).
- **Statuts de fait** : chaque fait est étiqueté **TEXTE OFFICIEL** (CGI annoté DGID, page officielle DGID, calendrier DGID, communiqué DGID, loi), **ANALYSE PROFESSIONNELLE** (cabinet/expert : Deloitte, Juridoc, expert fiscal), **PRESSE** (média), ou **RUMEUR/FORUM** (à confirmer).
- **Alerte majeure** : la **LFR 2026 a été mise en vigueur par décret présidentiel n° 2026-2416 du 19/11/2026, après rejet du projet par l'Assemblée nationale** (voir section 12). Les montants exacts des mesures LFR 2026 (IMF, timbre, droits fonciers) sont **NON VÉRIFIÉS — à confirmer** tant que le texte intégral n'est pas publié et repris dans un CGI consolidé.
- Le moteur de recherche web a renvoyé des résultats très bruités (contenus hors-sujet) sur plusieurs requêtes ; la méthode retenue a été le **scrape/téléchargement direct des sources primaires** (plan de repli type Firecrawl/curl), avec vérification article par article dans le texte du CGI.

---

## 1. IRPP — personnes physiques / entrepreneurs individuels

### 1.1 Barème progressif annuel de l'impôt sur le revenu

**Statut : TEXTE OFFICIEL** (CGI annoté janvier 2025, art. 173 ; identique à la page « Taux d'imposition » du site officiel DGID).

Le barème a été **institué/modifié par la loi n° 2022-19 du 27 mai 2022** (LF 2022 — réforme d'ensemble de l'IR), telle qu'annotée à l'article 173 du CGI.

| Tranche de revenu net imposable annuel (FCFA) | Taux | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| 0 – 630 000 | 0 % | art. 173, 1 (loi 2022-19 du 27/05/2022) | CGI annoté janv. 2025 DGID (CGI-2025.pdf, p. 81-82) + dgid.sn/loi-reglement | 02/12/2026 |
| 630 001 – 1 500 000 | 20 % | art. 173 | idem | 02/12/2026 |
| 1 500 001 – 4 000 000 | 30 % | art. 173 | idem | 02/12/2026 |
| 4 000 001 – 8 000 000 | 35 % | art. 173 | idem | 02/12/2026 |
| 8 000 001 – 13 500 000 | 37 % | art. 173 | idem | 02/12/2026 |
| 13 500 001 – 50 000 000 | 40 % | art. 173 | idem | 02/12/2026 |
| > 50 000 000 | 43 % | art. 173 | idem | 02/12/2026 |

- Le revenu imposable est **arrondi au millier de francs inférieur** (art. 173, 1).
- **Dérogation RCM** (art. 173, 2, loi 2022-19) : retenues à la source spécifiques sur capitaux mobiliers (ex. plus-values via société de gestion : RAS 25 %).
- Réduction de revenu pour **artisans** et contribuables du réel simplifié adhérents d'un centre de gestion agréé : **-15 %** (art. 172).
- Réduction d'impôt pour **charge de famille** (quotient, art. 174 et s.) — mécanisme de parts existant, à reprendre du CGI pour tout calcul (art. 174-178).
- **Récupération exceptionnelle** : revenus couvrant plusieurs années → imposition lissée/répartie (art. 171).

### 1.2 Salaires : abattement déductible (régime de l'entrepreneur salarié et des dirigeants)

| Paramètre | Valeur | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| Abattement forfaitaire sur revenus salariaux | **30 %** (représentatif des cotisations retraite obligatoires + frais de fonction/emploi) | art. 168, b | CGI annoté janv. 2025 (CGI-2025.pdf) | 02/12/2026 |
| **Plafond de l'abattement 30 %** | **900 000 FCFA/an** | art. 168, b | idem | 02/12/2026 |
| Pensions et rentes viagères | abattement 30 % **non** opéré | art. 168, in fine | idem | 02/12/2026 |
| Abattement spécial agents de l'État à l'étranger | 10 % (20 % hors zone CFA), avant le b) | art. 168, a | idem | 02/12/2026 |

⚠ **Attention aux sources secondaires** : des sites de paie reprennent encore l'ancien plafond (180 000 FCFA/an) et d'anciens barèmes mensuels (ex. tranches 75 000/240 000/800 000 FCFA à 16/21/24 % — vus sur loidici.biz le 02/12/2026, non retenus : **périmés/incohérents avec le CGI annoté 2025**). Le plafond en vigueur vérifié est **900 000 FCFA** (art. 168, CGI annoté janv. 2025).

### 1.3 Régimes de l'entrepreneur individuel : réel normal / réel simplifié / CGU

| Régime | Qui | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| Réel (normal) | déclaration résultat au plus tard le **30 avril** N+1 | art. 133 (déclaration) + calendrier DGID (art. 30, 59, 60, 70, 73, 113, 133) | CGI-2025.pdf + calendrier-declarations-annuelles.pdf (dgid.sn) | 02/12/2026 |
| Réel simplifié | mêmes obligations déclaratives que l'art. 31 | art. 133 in fine | CGI-2025.pdf | 02/12/2026 |
| **CGU — Contribution Globale Unique** | **personnes physiques dont CA annuel TTC ≤ 50 000 000 FCFA** (biens ou services) | art. 135 | CGI-2025.pdf + dgid.sn/loi-reglement | 02/12/2026 |

**CGU (art. 134-147)** — régime global représentatif de : IR-BIC + impôt du minimum fiscal + CEL + TVA + CFCE + licence débits de boissons (art. 134). Le contribuable CGU **reste redevable des retenues à la source** (art. 134 in fine ; art. 137 : RAS opérées sur les CGU = recettes **définitivement** acquises au Trésor).

| Paramètre CGU | Valeur | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| Taux CGU — prestataires de services | **5 % du CA** | art. 141, I (loi 2019-17 du 20/12/2019) | CGI-2025.pdf + dgid.sn/loi-reglement | 02/12/2026 |
| Taux CGU — commerçants et producteurs | **2 % du CA** | art. 141, I | idem | 02/12/2026 |
| Minimum de perception — prestataire | **30 000 FCFA/an** | art. 141, II | CGI-2025.pdf | 02/12/2026 |
| Minimum de perception — commerçant | **25 000 FCFA/an** | art. 141, II | idem | 02/12/2026 |
| Exclusions CGU | BNC ; personnes visées à l'art. 51 ; vente/lotissement/location d'immeubles/gestion immobilière | art. 136 | idem | 02/12/2026 |
| Option pour le réel | notification au plus tard le **31 janvier** de l'année d'imposition ; option totale et irrévocable | art. 138 | idem | 02/12/2026 |
| Établissement | sur le CA réalisé du 01/01 au 31/12 de l'année précédente | art. 143 | idem | 02/12/2026 |
| **Acomptes CGU** | **2 acomptes de 1/3 chacun**, versés dans les **15 premiers jours de mars et de mai** | art. 144 | idem | 02/12/2026 |
| Déclaration annuelle CGU | **28 ou 29 février** (calendrier DGID) = « avant le 1er mars » (texte art. 147, l. 3779) | art. 147 + calendrier DGID | calendrier-declarations-annuelles.pdf (dgid.sn) | 02/12/2026 |

⚠ **Pas de « franchise en base » à la française au Sénégal** : le régime des petits entrepreneurs est la CGU (aucun article de « franchise de TVA » trouvé dans le CGI annoté 2025 ; la CGU remplace la TVA sous le seuil de 50 M FCFA).

### 1.4 Impôt du minimum fiscal (personnes physiques)

**Statut : TEXTE OFFICIEL** (art. 270-274, refondu par la loi 2022-19).

| Catégorie (art. 270) | Tarif annuel (art. 274) |
|---|---|
| Exceptionnelle (CEL et CA HT > 500 M FCFA ; ou valeur locative ≥ 12 M) | 24 000 FCFA |
| 1re catégorie (CEL et CA HT entre 250 M et 500 M ; VL entre 2 M et 12 M) | 8 000 FCFA |
| 2e catégorie (CEL et CA HT entre 50 M et 250 M ; VL entre 1 M et 2 M) | 4 500 FCFA |
| 3e catégorie (VL entre 600 000 et 1 000 000) | 2 400 FCFA |
| 4e catégorie (autres résidents) | 600 FCFA |

Source : CGI-2025.pdf (p. 126-128). Exonérations : art. 271 (indigents, militaires, étudiants à charge, invalides ≥ 50 %, etc.). **Taxe représentative de l'impôt du minimum fiscal (TRIMF)** : retenue à la source sur salaires/pensions au profit des collectivités territoriales (art. 275 et s.) — **taux exact : NON VÉRIFIÉ — à confirmer** (art. 276-277 non extraits).

### 1.5 Acomptes IR (BIC/BNC) et retenues salariales

| Obligation | Échéance / mécanisme | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| **1er acompte IS/IR** | **dans les 15 premiers jours de février** ; chaque acompte = **1/3 de l'impôt dû** sur le dernier exercice imposé | art. 214 | CGI-2025.pdf + calendrier DGID (« 1er acompte IS/IR — 15 février — art. 40 et 214 ») | 02/12/2026 |
| **2e acompte IS/IR** | **au plus tard le 30 avril** (texte art. 214) ; le calendrier DGID affiche « 2e acompte — 31 mars » | art. 214 | idem | 02/12/2026 — **divergence texte/calendrier signalée** |
| **Solde IS/IR** | **au plus tard le 15 juin**, spontanément | art. 214 | idem | 02/12/2026 |
| Déclarations de résultat (IR et IS) | **30 avril** | art. 30, 59, 60, 70, 73, 113, 133 + calendrier DGID | calendrier-declarations-annuelles.pdf | 02/12/2026 |
| Retenues salariales IR | retenue **au moment du paiement** (art. 183) ; **versement dans les 15 premiers jours du mois suivant** (art. 185) | art. 183-186 | CGI-2025.pdf | 02/12/2026 |
| Retenues salariales — régimes simplifiés | réel simplifié et CGU : versement **trimestriel** (15 premiers jours de janvier, avril, juillet, octobre) | art. 185 | idem | 02/12/2026 |
| Retenues mensuelles ≤ 20 000 FCFA | report du versement possible | art. 185 in fine | idem | 02/12/2026 |
| Employeur n'ayant pas retenu | redevable personnellement + pénalité art. 671 non récupérable sur les salariés | art. 188 | idem | 02/12/2026 |
| État récapitulatif des salaires (1024 et annexes) | **31 janvier** | art. 191 + calendrier DGID | calendrier DGID | 02/12/2026 |

---

## 2. IS — Impôt sur les sociétés

| Paramètre | Valeur | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| **Taux normal IS** | **30 % du bénéfice imposable** (fraction < 1 000 F négligée) | art. 36 | CGI-2025.pdf (p. 34-35) + dgid.sn/loi-reglement (« IS 30 % — Taux normal ») | 02/12/2026 |
| Crédit d'impôt RCM (dividendes etc., art. 203/208) | imputable sur l'IS ; reportable **3 ans**, reliquat restituable (art. 693) | art. 37 | CGI-2025.pdf | 02/12/2026 |
| **IMF — impôt minimum forfaitaire** | **0,5 % du CA HT** de l'année précédant celle de l'imposition | art. 40 | CGI-2025.pdf + dgid.sn/loi-reglement (« IMF 0,5 %, plafonnée 5 000 000 ») | 02/12/2026 |
| **Plafond IMF** | **5 000 000 FCFA** (en aucun cas supérieur) | art. 40 (loi 2019-17 du 20/12/2019) | idem | 02/12/2026 |
| **Plancher IMF** | aucun plancher chiffré trouvé dans art. 40 extrait — **NON VÉRIFIÉ — à confirmer** (et la LFR 2026 annonce une « modification des minima et maxima de perception » de l'IMF, section 11) | — | juridoc.sn (note LFR 2026) | 02/12/2026 |
| Qui paie l'IMF | sociétés et personnes morales passibles de l'IS (art. 4) ; dues si déficit ou IS < IMF | art. 38 | CGI-2025.pdf | 02/12/2026 |
| Base CA pour l'IMF (circulaire 0000504 du 15/01/2016, annotée) | à défaut d'états financiers : CA comptabilisé/déclaré à la TVA (CA taxable + CA exempté), régularisation à l'échéance du 2e acompte ; cumul des 2 premiers acomptes ≥ 0,5 % du CA définitif | annot. art. 40 | CGI-2025.pdf | 02/12/2026 |
| CA de référence « contribution minimale » (banques / assurances / droit commun) | définitions détaillées art. 40bis/ter (CA = ventes + prestations + autres produits + subventions d'exploitation ciblées + PV cessions habituelles ; banques : produits financiers etc. ; assurances : primes etc.) | art. 337, 4-6 (loi 2018-10) | CGI-2025.pdf (l. 7965-7980) | 02/12/2026 |
| **Acomptes IS** | 1er : **15 premiers jours de février** ; 2e : **au plus tard 30 avril** (calendrier DGID : 31 mars) ; chacun = **1/3 de l'impôt dû N-1** ; solde **15 juin** | art. 214 + art. 40 | CGI-2025.pdf + calendrier DGID | 02/12/2026 |
| Déclaration IS + annexes | **30 avril** | calendrier DGID (art. 30, 59, 60, 70, 73, 113, 133) | calendrier-declarations-annuelles.pdf | 02/12/2026 |

### Taux réduits d'IS

- **Aucun taux réduit d'IS généralisé n'a été vérifié dans le CGI annoté janvier 2025** (aucune occurrence de « taux réduit » dans la section IS du texte extrait ; le seul « taux réduit » trouvé concerne la TAF, art. 404, et la TVA, art. 369). **Toute rumeur d'IS à 25 % ou à 15 % généralisé : NON VÉRIFIÉ — à confirmer.**
- Régimes de faveur existants (exonérations/atténuations par agrément) : entreprises nouvelles et programmes d'investissement (art. 249-252, cités par art. 263 CFCE), entreprises franches d'exportation (art. 253 ; statut EFE **prorogé jusqu'au 31/12/2025** par la LF 2025 — Deloitte).
- **LFR 2026** : **réduction de 50 % de l'IS + suspension de TVA + avantages douaniers pour les logements économiques et sociaux agréés** (Juridoc, note d'analyse du 19/11/2026 — ANALYSE PROFESSIONNELLE ; détails d'application **NON VÉRIFIÉS — à confirmer**, décret et arrêtés non intégrés au CGI vérifié).

---

## 3. TVA

| Paramètre | Valeur | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| **Taux standard** | **18 %** | art. 369 | CGI-2025.pdf (l. 9328) + dgid.sn/loi-reglement | 02/12/2026 |
| **Taux réduit** | **10 %** — prestations des établissements d'hébergement touristique agréés (hôtels, motels, villages de vacances, auberges, campements villageois, résidences hôtelières, appartements meublés — circulaire 0000504 du 15/01/2016 annotée) | art. 369 (loi 2015-06) | idem | 02/12/2026 |
| Taux « 9 % » évoqué par certains blogs pour la LF 2026 | **NON VÉRIFIÉ — à confirmer** (bettycompta.com inaccessible au 02/12/2026 ; aucun texte vérifié) | — | titre du blog bettycompta (extrait de recherche) | 02/12/2026 |
| Exonérations (liste) | art. 361 cité comme référence des opérations exonérées (art. 392, 5)) | art. 361 | CGI-2025.pdf | 02/12/2026 (liste intégrale non extraite) |
| **Précompte TVA (« retenue » TVA sur marchés publics)** | voir 3.1 | art. 372 | CGI-2025.pdf (l. 9417-9475) | 02/12/2026 |
| **Restitution du crédit de TVA** | voir 3.2 | art. 390-393 | CGI-2025.pdf (l. 9949-10097) | 02/12/2026 |
| **Facturation électronique obligatoire** | depuis **LFI 2025** ; amende = 25 % de la TVA facturée ou devant l'être, **plafonnée à 5 M FCFA par facture** | art. 447 mod. (loi 2025-02 LFI 2025) ; amende : art. 667, IV (renvoi art. 671) | CGI-2025.pdf (l. 10868-10897, 16961) + Deloitte (blog DTTL Afrique fr.) | 02/12/2026 |
| **Franchise en base** | **inexistante** — régime des petits = CGU (art. 134-141, section 1.3) | — | CGI-2025.pdf | 02/12/2026 |
| TVA des plateformes numériques étrangères | télé-déclaration « au plus tard dans les quinze premiers jours de [du mois suivant] » ; obligations déclaratives, collecte/reversement TVA transactions numériques | art. 6- et s. (chap. TVA) | CGI-2025.pdf (l. 8615-8637) | 02/12/2026 (détails : voir texte) |
| **Échéance précise de la déclaration/paiement TVA mensuelle dans le CGI** | **NON VÉRIFIÉ — à confirmer** (article non localisé dans le texte extrait ; la pratique DGID/praticiens est la déclaration mensuelle via SENTAX — vérifier l'article exact avant publication) | — | greps CGI-2025 non concluants | 02/12/2026 |

### 3.1 Précompte TVA sur marchés publics (art. 372) — l'équivalent SN de la « retenue à la source TVA »

**Statut : TEXTE OFFICIEL.** Ce n'est **pas** une fraction de TVA retenue : le payeur public **liquide et reverse l'intégralité de la TVA** à la place du fournisseur.

| Élément | Contenu vérifié (art. 372) |
|---|---|
| Opérations concernées | tout contrat payé par : a) **l'État, collectivités publiques, établissements publics, sociétés nationales, sociétés à participation publique majoritaire, exploitants/concessionnaires de services publics** (notamment eau, électricité, téléphone) ; b) **entreprises de BTP immatriculées au service en charge des grandes entreprises** ; c) **producteurs/importateurs de ciment** et **distributeurs de produits pétroliers** (pour le transport lors de vente/revente) |
| Redevable | **l'acquéreur** des biens / preneur des services |
| Liquidation | au **taux en vigueur** à la date du paiement (fait générateur) |
| Déclaration / versement | déclaration de précompte **distincte** de la déclaration de TVA ; versement au bureau de recouvrement compétent ; **État et collectivités publiques** : état spécifique + versement au crédit du compte « TVA précomptée » **avant la fin du mois suivant** la retenue |
| Justificatif | état joint : par entreprise — adresse, **NINEA**, n° et date de facture, **base, taux, montant de TVA retenue** |
| Déductibilité | la TVA précomptée est déductible **dans les conditions du Livre ; aucune taxe déductible si non déclarée** |
| Exclusions | fournisseurs/prestataires **immatriculés au SGE** ; livraisons aux **agences de l'État** ; client/fournisseur détenant ≥ **20 %** du capital de l'autre (hors opérations dont l'État bénéficiaire) ; fournitures d'énergie électrique aux concessionnaires ; (liste continue dans l'article) |

⚠ **Retenue IR sur marchés publics** : un taux de retenue IR dédié aux marchés publics (type « 5 % » ou « 8 % ») **n'a pas été vérifié** dans le CGI annoté 2025 — **NON VÉRIFIÉ — à confirmer**. Les retenues vérifiées sont : RAS salaires (art. 183-188), RAS capitaux mobiliers (art. 203/208, cf. art. 37), RVM/acompte provisionnel (art. 223, calendrier : acompte du **20 janvier**, liquidation définitive **20 juillet**), et précompte RAS « achats locaux/importations/CA » dont les produits sont définitivement acquis au Trésor pour les CGU (art. 137).

### 3.2 Crédit de TVA et délais de restitution (art. 390-393)

| Paramètre | Valeur | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| Qui peut demander la restitution | tout assujetti **sauf revendeurs en l'état** (exceptions : revendeurs sous conditions du 6 ; producteurs agricoles énergie jusqu'au 31/12/2021) | art. 390, 1 | CGI-2025.pdf (loi 2018-10) | 02/12/2026 |
| Montant minimal de la demande | **≥ 500 000 FCFA** | art. 390, 3 | idem | 02/12/2026 |
| Périodicité / prescription | demande **trimestrielle** ; au plus tard dans les **2 ans** de l'acquisition, sinon crédit **annulé de plein droit** | art. 391, 1 et 3 | idem | 02/12/2026 |
| Dépôt **mensuel** possible | **entreprises d'exportation (≥ 80 % du CA à l'export)** et **entreprises exécutant des marchés/contrats avec l'État, EP, sociétés nationales financés sur aides ou prêts extérieurs** | art. 391, 2 | idem | 02/12/2026 |
| TVA sur **investissements** | restituable **en totalité** | art. 390, 8 | idem | 02/12/2026 |
| Non remboursable | taxe supportée par établissements touristiques agréés et locations (pour leurs opérations) | art. 390, 9 | idem | 02/12/2026 |
| Caution | l'administration peut exiger une caution solvable et solidaire | art. 390, 5 | idem | 02/12/2026 |
| Pièces justificatives | descriptif d'activité + relevé des factures d'achat (3 colonnes : fournisseurs NINEA, dates/montants, taxes) + états (DMA import, marchés publics, CA détaillé…) | art. 392 | idem | 02/12/2026 |
| **Délai d'instruction** | **30 jours** à compter du dépôt | art. 393, 1 (loi 2020-33 du 22/12/2020) | idem | 02/12/2026 |
| **Délai de remboursement** | **15 jours** après approbation ; par **certificat de détaxe** (approbation ministre des Finances ou par délégation DG DGID) ; le certificat est **utilisable en paiement de tout impôt et transférable par endos** ; paiement en chèque/virement possible sur décision du ministre | art. 393, 2 (**LFI 2025**) | CGI-2025.pdf (annot. LFI 2025) + Deloitte LF 2025 | 02/12/2026 |

⚠ **Délais réels observés en pratique** : les délais réels de remboursement des crédits de TVA au Sénégal (souvent longs) **n'ont pas pu être vérifiés par une source chiffrée fiable en ligne au 02/12/2026 — NON VÉRIFIÉ — à confirmer** (presse économique SN à scruter ; le dispositif légal est celui ci-dessus). L'organisation de la restitution exige des pièces très détaillées (art. 392), ce que les praticiens décrivent comme la principale friction.

---

## 4. CFCE — Contribution forfaitaire à la charge des employeurs

**Statut : TEXTE OFFICIEL** (CGI Titre II du Livre I, art. 263-269 ; taux confirmé par la page officielle DGID « Taux d'imposition : CFCE 3 % »).

| Paramètre | Valeur | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| **Taux** | **3 %** | art. 267 | CGI-2025.pdf (l. 6911) + dgid.sn/loi-reglement | 02/12/2026 |
| **Assiette** | **masse salariale brute totale** : traitements, salaires, indemnité congés, gratifications, primes, indemnités de toute nature (hors remboursements de frais et prestations familiales) + avantages en argent/nature (évalués selon art. 166) | art. 266 (+ art. 265 : salaires concernés) | CGI-2025.pdf | 02/12/2026 |
| **Qui paie** | **exclusivement l'employeur** (personnes physiques, morales et organismes qui paient des salaires) ; **rien sur le salarié** | art. 263, 1 | idem + SenFormation (dossier pédagogique) | 02/12/2026 |
| Exonérés de droit commun | **État, collectivités locales, organismes publics/parapublics étrangers ou internationaux** | art. 263, 1 | CGI-2025.pdf | 02/12/2026 |
| Exonérations temporaires | entreprises visées à l'art. 253 (EFE) ; entreprises créant ≥ **50 emplois CDI stables** (3 ans) ; entreprises nouvelles éligibles art. 249-252 (5 ans, prolongé à **8 ans** si ≥ 200 emplois ou ≥ 90 % hors région de Dakar) ; **entreprises nouvelles hors SGE : 3 ans** (loi 2019-17) | art. 263, 2 et 4 | CGI-2025.pdf | 02/12/2026 |
| Exonération mines/hydrocarbures | prospection/recherche ; développement ; exploitation : 3 ans après première production | art. 264 (loi 2019-13) | idem | 02/12/2026 |
| **Échéance de versement** | **dans les 15 premiers jours du mois suivant** (mêmes conditions et délais que les retenues IR salaires, art. 183-199) ; **trimestriel** (janv./avr./juil./oct.) pour réel simplifié et CGU | art. 268 → art. 185 | idem | 02/12/2026 |
| Sanctions | celles de l'IR salaires (art. 671 etc.) | art. 269 | idem | 02/12/2026 |

Note (SenFormation, ANALYSE PROFESSIONNELLE) : la CFCE est un **impôt général versé à la DGID** ; une **part** de son produit est affectée à la formation professionnelle (historique : 5 % → 10 % (LF 2015) → 25 % (décret 2016-1033) → 50 % (2017) ; **part en vigueur en 2026 : NON VÉRIFIÉE**). Il n'existe **aucun droit de tirage individuel** (« récupérer sa CFCE » = mythe fréquent chez les PME, à ne pas transcrire dans le pack).

---

## 5. Contribution des patentes / CEL + CFPB

Depuis la réforme de 2013-2018, la « patente » sénégalaise = **CEL (Contribution Économique Locale)** à deux composantes, distincte de la **CFPB** (taxe foncière sur propriétés bâties, 5 % — page officielle DGID).

| Paramètre | Valeur | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| **CEL — composante valeur locative (CEL-VL)** : locaux loués ou occupés à titre gratuit | **15 % de la valeur locative** | art. 330, 1 (loi 2018-10) | CGI-2025.pdf (l. 7744-7749) + dgid.sn/loi-reglement | 02/12/2026 |
| **CEL-VL** : locaux/terrains/installations **inscrits à l'actif du bilan** | **20 % de la valeur locative** | art. 330, 2 | idem | 02/12/2026 |
| Locaux imposables CEL-VL | locaux, installations/agencements assimilables à des constructions, terrains inscrits au bilan ou pris en location (hors partie servant d'habitation) ; immeubles du loueur donnés en location pro : taxés **chez le locataire** | art. 329 (loi 2020-33) | CGI-2025.pdf | 02/12/2026 |
| Valeur locative | locaux loués = **loyer facturé** (vérifiable à la hausse si loyers notoirement connus supérieurs — rectification contradictoire) ; actif du bilan = selon art. 291 | art. 329, 2 | idem | 02/12/2026 |
| **CEL — composante valeur ajoutée (CEL-VA)** | **1 % de la VA** de l'exercice précédent ; **minimum 0,15 % du CA** N-1 ; **0,075 % du CA** pour secteurs à faible marge/prix réglementés (liste par arrêté n° 011492 du 24/05/2018 : revente en l'état céréales, sucre, huile, lait en poudre, ciment, cartes téléphoniques ; gaz butane domestique, stations-service, farine) | art. 337 (loi 2018-10) | CGI-2025.pdf (l. 7929-7937 + annot.) + dgid.sn/loi-reglement (« CEL-VA 1 %, VA plafonnée à 70 % du CA, min 0,15 % du CA ») | 02/12/2026 |
| Plafond d'assiette CEL-VA | VA **plafonnée à 70 % du CA** (page officielle DGID) | — (texte page DGID) | dgid.sn/loi-reglement | 02/12/2026 |
| Régimes substitutifs | télécoms : **0,30 % du CA** en lieu et place de la CEL-VA ; hydrocarbures (accords inter-États) : **0,02 % du CA** | art. 337, 8 (télécoms, loi 2018-10) et 337, 9 (hydrocarbures, loi 2019-13) | CGI-2025.pdf (l. 7985-7992) | 02/12/2026 |
| CEL-VA : année de création | **non exigible** ; due intégralement l'année de cessation | art. 338 (loi 2018-10) | CGI-2025.pdf | 02/12/2026 |
| Affectation | produit de la CEL-VA au profit de l'**ensemble des communes** | art. 339 | idem | 02/12/2026 |
| **Exclusions CEL (page officielle DGID)** | « La CEL ne s'applique pas aux télécommunications, hydrocarbures, installations portuaires et secteurs à faible marge soumis à un régime particulier » | — | dgid.sn/loi-reglement | 02/12/2026 |
| Redevables CEL | personnes exerçant commerce/industrie/profession et soumises à un régime du bénéfice réel (hors salariés) | calendrier DGID (réf. art. 329) | calendrier DGID | 02/12/2026 |
| **Échéance CEL-VL** | **31 janvier** | calendrier DGID (art. 329) | idem | 02/12/2026 |
| Échéance CEL-VA | **NON VÉRIFIÉ — à confirmer** (non affichée sur la page calendrier extraite) | — | calendrier DGID (absent de l'extrait) | 02/12/2026 |
| **CFPB** (taxe foncière bâtie) | **5 %** (page DGID + **art. 294 CGI**, l. 7172-7174) | art. 294 | dgid.sn/loi-reglement + CGI-2025 ; échéance CFPB/CFPNB : **31 janvier** (calendrier DGID, art. 314) | 02/12/2026 |
| **CGF — Contribution globale foncière (revenus fonciers ≤ 30 M FCFA)** | barème sur loyer brut annuel : 1/12 (≤ 12 M), 1,5/12 (12-18 M), 2/12 (≥ 18 M) ; **minimum de perception 30 000 FCFA** ; déclaration **avant le 1er février** (art. 79 ; calendrier DGID affiche 31 janvier) ; paiement fin février ou 3 versements fév/avr/juin | art. 79 (calendrier) | dgid.sn/loi-reglement + calendrier DGID + CGI l. 2559-2570 | 02/12/2026 |

⚠ « Plafonds de la patente » demandés par le cahier des charges : les plafonds vérifiés sont ceux ci-dessus (plafond VA à 70 % du CA ; plancher CEL-VA 0,15 % / 0,075 % du CA). Tout autre « plafond de patente » (ex. plafonds de rôles historiques) : **NON VÉRIFIÉ — à confirmer**.

---

## 6. Autres prélèvements pertinents pour les entreprises

| Prélèvement | Valeur vérifiée | Article / texte | Source | Dernière vérif |
|---|---|---|---|---|
| **Droit de timbre sur quittances / paiements en espèces** | **1 %** (introduit par **LFR 2025, loi 2025-17** ; applicable « depuis septembre 2025 » selon presse) | loi 2025-17 | dgid.sn/loi-reglement (« Droit de timbre sur les quittances 1 % — Loi 2025-17 ») + Senedoo + Topla | 02/12/2026 |
| **LFR 2026 — timbre** | **suppression pour paiements en espèces ≤ 100 000 FCFA** + « modification du seuil d'exonération et du taux » ; **application terrain contrastée en déc. 2026** (des commerçants continuent d'exiger le timbre) | décret 2026-2416 (LFR 2026) | Topla (presse/IA, 30/11/2026) + Juridoc (analyse) + Senedoo | 02/12/2026 — détails chiffrés du nouveau régime : **NON VÉRIFIÉ — à confirmer** |
| **Taxe sur les transferts d'argent / paiements mobiles marchands** | **0,5 % (plafond 2 000 F)** — LFR 2025 (loi 2025-17) ; **supprimée par la LFR 2026** (remplacée par contribution opérateurs) | loi 2025-17 puis décret 2026-2416 | dgid.sn/loi-reglement + Topla + presse (Afrique IT News, RSS 02/12/2026) | 02/12/2026 |
| **Contribution de solidarité économique (opérateurs de monnaie électronique)** — LFR 2026 | barème progressif **8 % / 9 % / 10 % du CA** des opérateurs ; **non déductible de l'IS** (selon expert interrogé par la presse) | décret 2026-2416 | Topla + Juridoc | 02/12/2026 — texte intégral **NON VÉRIFIÉ — à confirmer** |
| **TAF — Taxe sur les activités financières** | **17 %** des rémunérations brutes (intérêts, agios, commissions) ; **7 %** pour opérations finançant les ventes à l'export ; assujettis : banques, établissements financiers, intermédiation financière, **transferts d'argent** | art. 400-405 (assiette art. 403 ; taux art. 404, loi 2022-19) | CGI-2025.pdf (l. 10168-10260) | 02/12/2026 |
| **Retenues salariales** | IR salaires par retenue à la source (art. 183-188, cf. section 1.5) ; **TRIMF** (art. 275 et s.) ; charges sociales patronales/salariales : IPRES 14 % (régime général), CSS, CFCE 3 % — paramètres sociaux détaillés par praticiens (Socium, AfricaPaieRH — ANALYSE PROFESSIONNELLE, à revérifier chaque année) | art. 183 et s. ; art. 275 | CGI-2025.pdf + socium.link / africapaierh.com | 02/12/2026 |
| **Droits d'enregistrement — mutations à titre gratuit** | **10 %** | tarif CGI (Livre III) | CGI-2025.pdf (l. 12145, loi 2015-06) | 02/12/2026 |
| **Droits d'enregistrement — constitution de sociétés / cessions de parts ou d'actions / fonds de commerce** | **NON VÉRIFIÉ — à confirmer** (tarifs non localisés dans l'extraction ; la LFR 2026 modifie en outre les « tarifs fixes et proportionnels » des droits fonciers — Juridoc) ; ne rien chiffrer sans vérification au CGI 2026 consolidé | — | greps CGI-2025 ; Juridoc | 02/12/2026 |
| **« Taxe sur les capitaux »** (droit proportionnel sur apports/capital) | **NON VÉRIFIÉ — à confirmer** | — | — | 02/12/2026 |
| Taxe spéciale voitures de tourisme personnes morales | échéance **20 janvier** (calendrier, art. 553) ; liquidation TCA (conventions d'assurance) **15 juin** (art. 543) | art. 553 ; 543 | calendrier DGID | 02/12/2026 |
| Jeux de hasard (opérateurs / gains joueurs) | 20 % / 20 % — LFR 2025 (loi 2025-17) | loi 2025-17 | dgid.sn/loi-reglement | 02/12/2026 |
| Alcools/tabac/additions (LFI et LFR 2025) | alcools importés 65 %, boissons locales 40 %, tabac 100 %, taxes additionnelles 800/3 000 F par litre… | loi 2025-17 + LFI 2025 | dgid.sn/loi-reglement | 02/12/2026 |

---

## 7. CALENDRIER FISCAL SN (échéances vérifiées)

### 7.1 Échéances annuelles (calendrier officiel DGID « des déclarations à échéance annuelle » + CGI)

| Date | Obligation | Réf. CGI | Source | Dernière vérif |
|---|---|---|---|---|
| **20 janvier** | Acompte provisionnel RVM (sociétés ayant distribué) ; taxe spéciale voitures PM | art. 223 ; 553 | calendrier-declarations-annuelles.pdf (dgid.sn) | 02/12/2026 |
| **31 janvier** | **CEL-VL** (art. 329) ; **CFPB/CFPNB + surtaxe terrains** (art. 314) ; **État récapitulatif salaires 1024 + annexes** (art. 191) ; état ristournes/honoraires/gratifications (art. 256) ; état contrats location véhicules aux PM (art. 553) ; **CGF** (art. 79) ; option pour le réel (sortie CGU, art. 138) | cf. lignes | calendrier DGID + CGI-2025 | 02/12/2026 |
| **15 février** (dans les 15 premiers jours) | **1er acompte IS/IR** (= 1/3 de l'impôt N-1 ; avec l'IMF — art. 40 et 214) | art. 40, 214 | CGI-2025.pdf + calendrier DGID | 02/12/2026 |
| **28 ou 29 février** | Déclaration annuelle **CGU** | art. 147 | calendrier DGID | 02/12/2026 |
| **31 mars** (calendrier DGID) / **30 avril au plus tard** (texte art. 214) | **2e acompte IS/IR** — ⚠ divergence signalée entre le calendrier DGID et le texte du CGI ; retenir la date DGID en pratique et vérifier la consigne annuelle | art. 214 | calendrier DGID vs CGI-2025.pdf | 02/12/2026 |
| **30 avril** | **Déclarations de résultat IR/IS + annexes** ; taxe sur excédents de provisions techniques (assurances) ; (gérants sociétés civiles — art. 71) | art. 30, 59, 60, 70, 73, 113, 133 ; 45-46 ; 71 | calendrier DGID | 02/12/2026 |
| **15 juin** | **Solde IS/IR** ; liquidation de la TCA | art. 214 ; 543 | calendrier DGID | 02/12/2026 |
| **20 juillet** | Liquidation définitive sur revenus distribués (RVM) | art. 223 | calendrier DGID | 02/12/2026 |
| **31 juillet** | Rapport CAC / compte rendu (sociétés ayant distribué, art. 85) | art. 97 | calendrier DGID | 02/12/2026 |

### 7.2 Échéances mensuelles / périodiques (texte CGI)

| Obligation | Échéance | Article | Source | Dernière vérif |
|---|---|---|---|---|
| **Retenues salariales IR** + **CFCE** | **15 premiers jours du mois suivant** ; trimestriel (15 janv./avr./juil./oct.) pour réel simplifié et CGU | art. 185 ; 268 | CGI-2025.pdf | 02/12/2026 |
| **Précompte TVA** payeurs publics (État/collectivités) | déclaration sur état spécifique et versement **avant la fin du mois suivant** la retenue | art. 372, 2, c | CGI-2025.pdf | 02/12/2026 |
| Plateformes numériques (télé-déclaration) | dans les **15 premiers jours** (du mois suivant) | art. 6- s. | CGI-2025.pdf (l. 8615-8618) | 02/12/2026 |
| Déclaration/paiement TVA mensuelle | article précis **NON VÉRIFIÉ — à confirmer** (voir section 3) ; pratique : dépôt mensuel via SENTAX | — | greps non concluants | 02/12/2026 |
| **Acomptes CGU** (2 × 1/3) | **15 premiers jours de mars et de mai** | art. 144 | CGI-2025.pdf | 02/12/2026 |

⚠ Prorogations ponctuelles possibles par communiqué DGID (ex. vu sur la page Facebook DGID : états G n°12 bis / G n°50 bis prorogés au **1er mars 2026** — vu via extrait de recherche Facebook DGID le 02/12/2026, **source secondaire à reconfirmer sur dgid.sn**).

---

## 8. Sanctions fiscales (majorations, amendes, pénalités, intérêts de retard)

**Statut : TEXTE OFFICIEL** (Livre IV, Titre IV du CGI — art. 665 à 672, complétés par art. 221-222).

| Sanction | Taux / montant | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| **Intérêt de retard simple** (impôts nationaux non payés à l'échéance, y compris acomptes art. 214) | **5 %** du solde impayé **+ 0,5 % par mois ou fraction de mois** de retard supplémentaire | art. 665, I (loi 2018-10 pour le II) ; art. 221 (appel) | CGI-2025.pdf (l. 16847-16858) | 02/12/2026 |
| **Intérêt de retard — impôts locaux** (rôles ou déclarations) | **10 %** | art. 665, II | idem | 02/12/2026 |
| Intérêts aussi applicables | impôts versés suite à déclarations rectificatives (art. 626) ; actes soumis à enregistrement | art. 665, I in fine | idem | 02/12/2026 |
| Amende **générique** de manquement (non visé spécifiquement) | **200 000 FCFA** ; PV établi : **500 000 FCFA** ; défaut du registre art. 636 : **1 000 000 FCFA/an** ; plafond **1 000 000 FCFA** par PV pour manquements documentaires (dû autant de fois qu'il y a de documents manquants) | art. 667, I-II (loi 2015-06) | CGI-2025.pdf (l. 16876-16889) | 02/12/2026 |
| Amende de **5 000 000 FCFA** | défaut de comptabilité aux normes / **opposition à contrôle fiscal** / faux **NINEA** répété / tentatives de restitution frauduleuse / mention répétée de taxe indirecte non déclarée | art. 668, I | idem (l. 16974-16990) | 02/12/2026 |
| Tiers saisi inexécutant | amende **25 %** des montants de l'avis | art. 670 | idem | 02/12/2026 |
| **Pénalité de droit commun sur droits éludés** | **25 %** des droits (défaut de déclaration d'assiette ou de paiement, y compris moyen de paiement revenu impayé) | art. 671, I-II | idem (l. 17042-17048) | 02/12/2026 |
| Pénalité portée à **50 %** | 1) défaut de **reversement** d'impôts retenus/facturés ; 2) dissimulation de prix (enregistrement) ; 3) **abus de droit** ; 4) manœuvres/dissimulations/mauvaise foi ; 5) **taxation d'office** | art. 671, III | idem | 02/12/2026 |
| Pénalité portée à **100 %** | **récidive** ; activités **non déclarées** ; manquements constatés par PV (art. 614) | art. 671, IV | idem | 02/12/2026 |
| Amendes et pénalités **doublées en cas de récidive** | — | art. 671, VII | idem | 02/12/2026 |
| Manquement **facturation électronique** (LFI 2025) | **25 % de la TVA facturée (ou devant l'être), plafonné à 5 000 000 FCFA par facture** | art. 667, IV (renvoi art. 671) | CGI-2025.pdf (l. 16961) + Deloitte LF 2025 | 02/12/2026 |
| Non-déduction des montants payés sans **quitus fiscal** (contrats avec entités étrangères dans secteurs réglementés : BTP, ciment, mines/pétrole, concessions eau/électricité/téléphone) | montants **non déductibles de l'IS** si quitus fiscal de moins de 30 jours non réclamé avant paiement | LFI 2025 (loi 2025-02) | Deloitte (blog DTTL, « principales mesures LF 2025 ») | 02/12/2026 — article CGI exact **NON VÉRIFIÉ — à confirmer** |
| Sanctions pénales | délits et peines — chap. II (art. 672 et s.) ; dispositions communes art. 672 | Titre IV chap. II | CGI-2025.pdf (l. 17139 et s. ; 17075) | 02/12/2026 (détails non extraits) |

---

## 9. Contrôle fiscal DGID : types, procédure, droits du contribuable, contentieux

**Statut : TEXTE OFFICIEL** (CGI Livre IV : Titre I « Le contrôle de l'impôt », Titre V « Contentieux »).

### 9.1 Formes de contrôle (art. 578-585)

| Forme | Contenu | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| Contrôle sur pièces | examen des déclarations au bureau ; droit de demander éclaircissements/justifications | art. 580 (loi 2015-06) | CGI-2025.pdf (l. 14355-14420) | 02/12/2026 |
| **Contrôle inopiné** | contrôle physique des éléments (inventaires, caisse, marchandises…) | art. 581 | idem | 02/12/2026 |
| **Vérification de comptabilité** | agents grade **contrôleur** minimum ; vérification de la comptabilité complète | art. 582 | idem | 02/12/2026 |
| **ESFP** — examen de situation fiscale personnelle | examen contradictoire de l'ensemble de la situation fiscale (personne physique, cohérence patrimoine/revenus) | art. 583 | idem | 02/12/2026 |
| Intervention restitution / contrôles simultané et conjoint | contrôle sur place des demandes de restitution ; contrôles concertés (dont échanges internationaux) | art. 578-579 | idem | 02/12/2026 |
| Comptes mixtes | dispositions spéciales pendant l'ESFP | art. 585 | idem | 02/12/2026 |

### 9.2 Garanties du contribuable (art. 586-589)

| Garantie | Contenu | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| **Avis de vérification + Charte du contribuable** | avis préalable obligatoire avant vérification (art. 578/581/582) ; **Charte du contribuable** remise (rubrique « Avis de vérification et Charte du contribuable ») | art. 586 (loi 2015-06) | CGI-2025.pdf (l. 14577-14627) | 02/12/2026 |
| **Avis de passage** | avant les interventions des art. 578 et 581 | art. 587 | idem | 02/12/2026 |
| Lieu | siège ou principal établissement (règles d'exception prévues) | art. 588 | idem | 02/12/2026 |
| **Durée maximale** | **12 mois** à compter de la 1re intervention ; **4 mois** pour les entreprises dont CA ou dépenses **< 1 000 000 000 FCFA HT** par année vérifiée (loi 2019-13) ; prorogations dans des cas prévus | art. 589 | idem (l. 14666-14682) | 02/12/2026 |
| Réponses dématérialisées | réponses aux demandes de l'administration possibles par voie dématérialisée | (Livre IV, l. 14101/14519/14532) | idem | 02/12/2026 |

### 9.3 Procédures de rappel et délais de reprise

| Élément | Règle | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| Procédures de rappel | **procédure contradictoire** (section I), **constatations par procès-verbal** (section II, art. 613-614), **procédure d'office** (section III) | Livre IV, ch. V (art. ~630 et s.) | CGI-2025.pdf (l. 15023-15497) | 02/12/2026 (structure vérifiée ; détail articles non extraits un à un) |
| **Délai de reprise général** | **4 ans** à compter de l'infraction (erreurs, omissions, déclarations hors délais, autres infractions) ; **interruption** par notification de redressement, taxation d'office, PV, acompte, reconnaissance (nouveau délai complet) | art. 627 + circulaire 0000504 annotée | CGI-2025.pdf (l. 15634-15654) | 02/12/2026 |
| **Activité occulte** | reprise possible jusqu'à la **fin de la 10e année** (défaut de déclaration d'existence ou activité illicite) | art. 629, II | idem | 02/12/2026 |
| Réparations post-instance | omissions révélées par instance judiciaire/réclamation contentieuse : jusqu'à la fin de l'année suivant la décision, **max fin de la 10e année** | art. 629, III | idem | 02/12/2026 |

### 9.4 Contentieux (après la LFI 2025 — bouleversement majeur)

| Étape | Règle | Article CGI | Source | Dernière vérif |
|---|---|---|---|---|
| **Commissions de contentieux** | **SUPPRIMÉES par la LFI 2025** — art. 700 à 705 (commission spéciale d'enregistrement, commission paritaire de conciliation) **abrogés** (loi 2025-02 du 06/01/2025) | Titre V, ch. II | CGI-2025.pdf (l. 17482-17508, mentions d'abrogation) | 02/12/2026 |
| Réclamation préalable (dégrèvement/restitution/remboursement) | requête préalable ; forme et délais propres à chaque impôt ; réclamation dématérialisée possible (modalités DGID) | Titre V, ch. I (art. ~690 et s. ; LFI 2025) | CGI-2025.pdf (l. 17357-17424) + Deloitte LF 2025 | 02/12/2026 (délais chiffrés : à reprendre art. par art.) |
| **Recours gracieux** | demande de remise/modération au service | Titre V, ch. III, sect. I | CGI-2025.pdf (l. 17512) | 02/12/2026 |
| **Recours hiérarchique post-contrôle (nouveau)** | saisine du **ministre des Finances ou du DG DGID** : délai **2 mois** après notification du titre de perception ; **questions de droit** ; avec copies de la procédure ; irrecevable si acceptation du contribuable ou saisine préalable du tribunal ; décision notifiée dans **3 mois**, sinon **rejet implicite** | **art. 707-708** (art. 708 loi 2015-06) | CGI-2025.pdf (l. 17643-17672) | 02/12/2026 |
| Recours juridictionnel | contentieux de l'**assiette** et du **recouvrement** (tribunaux), après réclamation préalable | Titre V, ch. IV | CGI-2025.pdf (l. 17674-17782) | 02/12/2026 (structure vérifiée) |
| Sursis de paiement | à traiter lors de l'adaptation (articles du ch. IV non extraits — **NON VÉRIFIÉ — à confirmer**) | — | — | 02/12/2026 |

### 9.5 Pratique réelle du contrôle au Sénégal

- **PRESSE (titres vérifiés via Google Actualités SN, 02/12/2026)** : la période fin 2026 est marquée par la crise de la LFR 2026 (décret vs Parlement) ; l'Assemblée a adopté une **résolution contre le passage par décret** et convoqué une intercommission ; mise en garde aux comptables publics et agents des impôts (Juris-Intelligence) ; le Président a demandé une **exécution « sans délai »** (EnquetePlus). Des articles généraux sur le contrôle fiscal DGID n'ont pas pu être extraits intégralement dans le budget de cette recherche : **état des pratiques réelles de contrôle (fréquence, CCF, visites) : NON VÉRIFIÉ — à confirmer**.
- Le dispositif légal (avis + charte + durées + commissions supprimées + recours hiérarchique) vient d'être réformé en profondeur par la LFI 2025 : **toute procédure type du pack doit refléter art. 707-708 et non plus les commissions**.

---

## 10. E-SERVICES DGID (télédéclaration / télépaiement)

**Statut : TEXTE OFFICIEL** (pages officielles dgid.sn — rubriques « Entreprises » et « Services en ligne » ; communiqués DGID).

| Plateforme | Rôle officiel | URL | Source | Dernière vérif |
|---|---|---|---|---|
| **SENTAX** | « application web de la DGID pour **déclarer et payer impôts et taxes en ligne** » ; **ouverte aux contribuables CME1, CME2 et CPR le 30/09/2026** | portail lié depuis dgid.sn (lien « Portail SENTAX ») | dgid.sn/entreprises + communiqué DGID 30/09/2026 | 02/12/2026 |
| **SEN-ETAFI** | dépôt des **états financiers** | accès depuis dgid.sn/entreprises | dgid.sn/entreprises | 02/12/2026 |
| **E-Services DGID** | états annuels/trimestriels **loyers**, **sommes versées à des tiers**, états annuels **salaires**, transactions immobilières | **https://eservices2.dgid.sn** | dgid.sn (lien en page d'accueil) + dgid.sn/entreprises | 02/12/2026 |
| **DGID Digitale** | **quitus fiscal**, attestation d'imposition / non-imposition, autres services | lien depuis dgid.sn/entreprises | dgid.sn/entreprises | 02/12/2026 |
| **Mon Espace Perso (MEP)** | **particuliers et entreprises de CA ≤ 100 M FCFA** : obligations déclaratives ; **paiement en ligne en service depuis le 17/07/2026** | lien « Mon espace perso » sur dgid.sn | dgid.sn/entreprises + article DGID « mise en service du paiement en ligne MEP » (17/07/2026) | 02/12/2026 |
| **SenTimbre** | « votre timbre fiscal en quelques clics » ; **lancement 17-20 juillet 2026**, plateforme unique des timbres fiscaux | lien depuis dgid.sn | articles DGID 17 et 22/07/2026 + Ndarinfo (presse) | 02/12/2026 |
| **Max-IT (Orange) — « FAY SAMA IMPÔT »** | paiement de **tous** impôts/taxes/droits via l'app Max-IT (menu Paiement → FAY SAMA IMPÔT), lancé par communiqué du **12/11/2025** ; presse : paiements « effectifs » (DakarActu) | — | communiqué DGID 12/11/2025 (dgid.sn) | 02/12/2026 |
| Télé-déclaration des **plateformes numériques** | interface dédiée prévue par le CGI (art. 6- s.) | — | CGI-2025.pdf | 02/12/2026 |

**Ce qui marche vs sur le papier (état vérifiable au 02/12/2026) :**
- **Marche** (preuves officielles/presse récentes) : l'écosystème se déploie vite — SenTimbre et paiement MEP (juillet 2026), SENTAX étendu CME1/CME2/CPR (septembre 2026), Max-IT (novembre 2025). Les pages dgid.sn sont vivantes et les communiqués nombreux (2025-2026).
- **Réserves documentées** : (i) la LFR 2026 **n'était pas encore intégralement publiée au Journal officiel fin novembre 2026** selon l'analyse Juridoc (recommandation explicite de publication) — d'où des champs NON VÉRIFIÉ ci-dessus ; (ii) **terrain timbre** : des points de vente continuaient d'exiger le timbre de 1 % après sa suppression ≤ 100 000 F (Topla, fin nov. 2026) ; (iii) le site dgid.sn a connu des indisponibilités signalées par des tiers (SenFormation indiquait ne pas pouvoir consulter les pages DGID à la rédaction de son dossier) ; (iv) **aucun retour d'expérience quantifié** (taux d'échec, délais réels de remboursement via certificats) n'a été trouvé en ligne — **NON VÉRIFIÉ — à confirmer**.
- **Domaine officiel** : le site officiel vérifié est **www.dgid.sn** (Ministère de l'Économie, des Finances et du Plan). Les URLs dgid.gouv.sn parfois citées : **NON VÉRIFIÉES** au 02/12/2026 (ne pas utiliser sans test).

---

## 11. SOURCES OFFICIELLES — où télécharger + LF 2026/LFR 2026

| Source | URL | Statut au 02/12/2026 |
|---|---|---|
| **CGI annoté, édition janvier 2025** (DGID, PDF officiel — base des vérifications de ce rapport) | https://www.dgid.sn/storage/docs/CGI-2025.pdf | TÉLÉCHARGÉ ET VÉRIFIÉ (8,1 Mo ; annoté, intègre LFI 2025) |
| CGI annoté édition 2019 (DGID) | https://www.dgid.sn/storage/docs/CGI-2019.pdf | lien officiel affiché sur dgid.sn/loi-reglement |
| **CGI texte voté 27/12/2012** (miroir, structure d'origine) | https://a-tla.org/sites/default/files/2025-11/Code-G%C3%A9n%C3%A9ral-des-Imp%C3%B4ts%20-%20Senegal.pdf | TÉLÉCHARGÉ (utile pour retrouver la numérotation d'origine ; **taux périmés**) |
| CGI annoté janvier 2023 (cabinet Kof Experts) | https://kof-experts.sn/wp-content/uploads/2024/04/CGI-annote-Janvier-2023.pdf | TÉLÉCHARGÉ (controle croisé numérotation/taux 2023) |
| **Page « Lois et règlements / Taux d'imposition » DGID** | https://www.dgid.sn/loi-reglement | VÉRIFIÉE (barème IR, IS, IMF, TVA, CFCE, CFPB, CGU, CEL, mesures LFR/LFI 2025) |
| **Calendrier officiel des déclarations annuelles DGID** | https://www.dgid.sn/storage/docs/calendrier-declarations-annuelles.pdf | TÉLÉCHARGÉ ET VÉRIFIÉ |
| Espace Entreprises DGID (téléservices) | https://www.dgid.sn/entreprises | VÉRIFIÉE |
| E-Services DGID | https://eservices2.dgid.sn | lien officiel (page d'accueil dgid.sn) |
| **JORADP — Journal officiel** (LF/LFR + décrets) | https://journoff.gouv.sn | site officiel de référence (donné par le contexte mission). ⚠ **Non résolu en DNS depuis le serveur de recherche au 02/12/2026** (tous les `*.gouv.sn` échouent en résolution locale — limitation réseau probable, pas preuve de site mort) : **à vérifier depuis un navigateur ordinaire**. **Parution intégrale de la LFR 2026 signalée non encore effective fin nov. 2026** (Juridoc/Topla). LF 2026 = **loi n° 2025-19 du 22/12/2025** (référence vue dans les liens Juridoc). **Contenu LF 2026 : NON VÉRIFIÉ article par article — à confirmer.** |
| **LFR 2026 : décret présidentiel n° 2026-2416 du 19/11/2026** (mise en vigueur du projet de LFR) + projet (Direction générale du Budget) | note Juridoc : https://juridoc.sn/fr/paroles-experts/84/note-d-analyse-appreciation-juridique-et-fiscale-de-la-mise-en-vigueur-de-la-lfr-2026-par-le-decret-n--2026-2416-du-19-novembre-2026 (cible le décret via https://juridoc.sn/app/recherche/document/decret-n--2026-2416-.../273687 — **lien direct renvoyant 404 au 02/12/2026**) ; projet : https://budget.sec.gouv.sn | note Juridoc vérifiée (200) ; **lien direct du décret = 404 → rechercher « décret n° 2026-2416 » sur juridoc.sn ou journoff.gouv.sn** ; texte intégral **NON EXTRAIT — à confirmer** |
| Analyse juridique LFR 2026 (Dr Saliou Dieye, Juridoc) | https://juridoc.sn/fr/paroles-experts/84/note-d-analyse-appreciation-juridique-et-fiscale-de-la-mise-en-vigueur-de-la-lfr-2026-par-le-decret-n--2026-2416-du-19-novembre-2026 | EXTRAIT INTÉGRALEMENT (6 mesures : IMF, contribution solidarité, timbre, droits fonciers, logements sociaux, marquage fiscal) |
| LFI 2025 = loi n° 2025-02 (annotée « du 06/01/2025 » dans le CGI DGID ; Deloitte la date « 28/12/2024 ») | mesures : Deloitte https://edu-ndu-blog-dttl.odoo.com/blog/fiscalit%C3%A9-des-entreprises-8/s%C3%A9n%C3%A9gal-les-principales-mesures-importantes-de-la-loi-de-finances-pour-2025-593 | EXTRAIT (quitus fiscal, facturation électronique + amende 25 %/5 M, bénéficiaires effectifs 1 M, restitution TVA 15 j, EFE prorogée) — divergence de date à trancher sur JORADP |
| LFR 2025 = **loi n° 2025-17** (jeux 20 %, transferts 0,5 % plafond 2 000 F, timbre quittances 1 %, alcools/tabac) | https://www.vie-publique.sn/documents/1866/projet-loi-de-finances-rectificative-2025 + page taux DGID | vue via page DGID (officiel) + extrait de recherche vie-publique.sn |
| Prescripeteurs/veille : Budget (notes explicatives LFR) | https://budget.sec.gouv.sn | cité par Juridoc |
| Guides cabinets (veille 2026) : Deloitte « principales réformes 2025-2026 » ; BettyCompta « réformes fiscales 2025-2026 » | (URL Deloitte exacte non capturée ; BettyCompta https://bettycompta.com/blog/senegal-reformes-fiscales-2025-2026 **inaccessible** au 02/12/2026) | titres vérifiés via Google Actualités/recherche ; **contenu NON VÉRIFIÉ** (TVA 9 % évoquée par BettyCompta : à confirmer) |

**Points clés LF 2026 (loi 2025-19) / LFR 2026 — synthèse des éléments vérifiés :**
1. LF 2026 adoptée fin 2025 (loi 2025-19 du 22/12/2025) ; contexte : pression du FMI sur la dette (RFI) ; mobilisation fiscale accrue (~414,7 Mds FCFA d'impôts en plus selon Africtelegraph — PRESSE, chiffre non vérifié sur texte).
2. **LFR 2026 rejetée par l'Assemblée (03/11/2026), mise en vigueur par décret présidentiel (19/11/2026)** — crise institutionnelle en cours (résolution de l'AN contre ; menaces de dissolution ; exécution ordonnée « sans délai »).
3. Mesures fiscales LFR 2026 communiquées : IMF (minima/maxima modifiés), contribution de solidarité économique opérateurs de monnaie électronique (8-10 % du CA), timbre (seuil/taux modifiés ; suppression ≤ 100 000 F espèces), droits fonciers (tarifs modifiés), logements sociaux (IS -50 %, TVA suspendue, avantages douaniers), marquage fiscal (obligations + sanctions + saisies).
4. **Conséquence pratique pour tout document légal** : la validité des dispositions LFR 2026 est juridiquement contestable (analyse Juridoc) — ne jamais citer un chiffre LFR 2026 sans la mention « décret 2026-2416, texte non consolidé ».

---

## 12. PRATIQUE RÉELLE (presse, cabinets, terrain)

| Sujet | Ce qui est vérifié (statut) | Source | Dernière vérif |
|---|---|---|---|
| **Crise LFR 2026** | Décret présidentiel maintenu malgré le rejet parlementaire ; résolution de l'AN contre ; mise en garde aux agents (Juris-Intelligence) ; « exécution sans délai » (EnquetePlus) ; enjeu aide du FMI (Le Monde) ; menace de dissolution (Africanews) ; « mille et une interprétations » (Ouestaf) ; risque sur la LF 2027 (Sika Finance) | Google Actualités SN (titres), Juridoc (analyse complète) | 02/12/2026 — PRESSE/ANALYSE |
| **Timbre 1 % espèces** | Introduit sept. 2025 (loi 2025-17), supprimé ≤ 100 000 F fin 2026 (LFR 2026) mais **encore exigé par certains commerçants** en déc. 2026 | Topla (presse/IA) + Senedoo + page taux DGID | 02/12/2026 — PRESSE + TEXTE OFFICIEL mixte |
| **CFCE et PME** | Confusion fréquente : « récupérer sa CFCE » = mythe ; part affectée à la formation variable et **part 2026 inconnue** ; guichet 3FPT = demande de plan de formation, sans lien avec les montants versés | SenFormation (dossier documenté Cour des comptes/ONFP) | 02/12/2026 — ANALYSE PROFESSIONNELLE |
| **Cotisations sociales** (contexte paie) | IPRES 14 % (plafond salarial mensuel évoqué 432 000 FCFA par AfricaPaieRH), CFCE 3 %, CSS — guides praticiens à revérifier annuellement | Socium, AfricaPaieRH, Weplanify (extraits de recherche) | 02/12/2026 — ANALYSE PROFESSIONNELLE (plafonds : à confirmer sur règlement IPRES) |
| **Facturation électronique** | Obligatoire depuis LFI 2025 (portail public de facturation/dématérialisation ; amendes 25 % plaf. 5 M/facture) ; **état réel du déploiement du portail : NON VÉRIFIÉ — à confirmer** (aucun communiqué de lancement trouvé) | Deloitte LF 2025 + CGI-2025 (art. 447) | 02/12/2026 |
| **Remboursement crédit de TVA (délais réels)** | Cadre légal strict (art. 390-393) mais **délais réels non quantifiés en ligne** — thème récurrent de frustration des entreprises selon la presse régionale ; données SN chiffrées : **NON VÉRIFIÉ — à confirmer** | CGI-2025 + RSS presse régionale (titres) | 02/12/2026 |
| **Forums / rumeurs** | Aucun forum exploitable (Afrique/francophone SN) indexé proprement par le moteur au 02/12/2026 ; rumeurs détectées : « TVA 9 % en LF 2026 » (BettyCompta, inaccessible), « IS réduit à 25 % » — **toutes NON VÉRIFIÉES — à ne pas intégrer sans texte** | recherche web | 02/12/2026 |
| **Site DGID** | Actif et très mis à jour (communiqués 2025-2026), mais indisponibilités signalées par des tiers ; « praticiens ne peuvent pas toujours consulter les pages » (SenFormation) | dgid.sn + SenFormation | 02/12/2026 — PRESSE/ANALYSE |
| **Anciennes sources à bannir** | Barèmes mensuels IR périmés (16/21/24 % sur tranches 75k-2,4M) encore diffusés par des sites de paie génériques (loidici.biz, etc.) ; l'abattement 180 000 F n'existe plus (900 000 F depuis la réforme art. 168) | loidici.biz (extrait) vs CGI-2025 | 02/12/2026 — signal d'alerte pour le pack |

---

## Récapitulatif des NON VÉRIFIÉS (à confirmer avant toute publication)

1. Taux exacts de la **LFR 2026** hors mesure « contribution solidarité 8-10 % » et « timbre ≤ 100 000 F » (IMF minima/maxima, tarifs droits fonciers, marquage fiscal) — décret 2026-2416, texte intégral non consolidé.
2. Contenu article par article de la **LF 2026 (loi 2025-19)** — CGI édition 2026 pas encore trouvé en ligne.
3. **Échéance précise** de la déclaration/paiement TVA mensuelle dans le CGI (article à localiser).
4. **Retenue IR dédiée aux marchés publics** (taux type 5 %/8 %) — non trouvée dans le CGI annoté 2025.
5. **Taux de la TRIMF** (art. 276-277 non extraits).
6. **Droits d'enregistrement** : constitution de sociétés, cessions de parts/actions, fonds de commerce — tarifs non vérifiés (et LFR 2026 modifie les tarifs fonciers).
7. « Taxe sur les capitaux » en tant que telle — NON VÉRIFIÉE.
8. Délais **réels** de remboursement du crédit de TVA — données quantifiées absentes.
9. État réel du déploiement de la **facturation électronique** (portail public).
10. Divergence **2e acompte IS/IR** : 31 mars (calendrier DGID) vs 30 avril (art. 214) — trancher via consigne annuelle DGID.
11. Date exacte de la LFI 2025 : 28/12/2024 (Deloitte) vs 06/01/2025 (annotations CGI DGID) — trancher sur JORADP.
12. Pratiques réelles quantifiées du contrôle fiscal DGID (fréquences, durées observées) et retours d'expérience des e-services.

## Fichiers locaux de preuve (conservés)

- `~/projects/paperasse-sn/recherche/_brut/CGI-2025.txt` — texte intégral du CGI annoté janvier 2025 (DGID) converti (17 892 lignes).
- `~/projects/paperasse-sn/recherche/_brut/cgi-annote-2023.txt` — CGI annoté janvier 2023 (Kof Experts) ; `cgi-senegal.txt` — CGI 2012 texte voté ; `garecgo-calendrier.txt` — calendrier GarecGo avril 2025 (secondaire).
- `~/projects/paperasse-sn/recherche/_brut/recherche_q01-08.json`, `recherche_q09-18.json` — résultats bruts de recherche (traçabilité).
- `~/projects/paperasse-sn/recherche/_brut/calendrier-dgid.txt`, `dgid-home.html`, `dgid-loi.html` — pages officielles DGID capturées le 02/12/2026.
