# D — Données juridiques Sénégal, forks de « paperasse » et écosystème

> Recherche documentaire — aucune donnée inventée ; chaque fait renvoie à une URL vérifiée le **02/12/2026**.
> Tests de joignabilité (DNS/HTTP) effectués depuis un serveur **hors Sénégal** : un site `.sn` peut être joignable localement à Dakar mais pas depuis l'étranger. Les conclusions « injoignable » sont à re-tester depuis le Sénégal avant décision définitive.
> Constat général de départ : le moteur de recherche utilisé s'est révélé très bruyant sur les requêtes génériques (« portail », « Sénégal »), donc les vérifications ont été faites **directement sur les sites** (extraction + DNS/HTTP + navigateur réel) plutôt qu'en se fiant aux snippets.

---

## 1. FORKS de github.com/romainsimon/paperasse

### 1.0 Le repo d'origine (contexte)

| Attribut | Valeur | Source |
|---|---|---|
| Repo | https://github.com/romainsimon/paperasse | API GitHub |
| Description | « 🇫🇷 Skills pour agents IA spécialisés dans la bureaucratie française : Comptable, Notaire, … » | API GitHub |
| Licence | **MIT** (LICENSE + docs) | API GitHub |
| Activité | créé 2026-02-05, dernier push **2026-11-12**, 2 647 étoiles, **202 forks** | API GitHub |
| Skills (6) | `commissaire-aux-comptes`, `comptable`, `controleur-fiscal`, `fiscaliste`, `notaire`, `syndic` (un dossier = un skill, `SKILL.md` + `references/` + `data/` + `scripts/` + `integrations/`) | arbre Git (`git/trees?recursive=1`), 430 entrées = 356 fichiers + 74 dossiers |
| Structure | `data/`, `templates/`, `evals/` (jeux de cas), `integrations/` (Qonto, Stripe…), `docs/`, `marketplace.json`, `evals/` | arbre Git |

Les 202 forks sont pour la plupart des **clones passifs** (0 modification après fork). Deux forks « juridictionnels » documentés existent : Tunisie et Belgique (ci-dessous). Un fork « FRA-DOM » (outre-mer français) est apparu dans la liste (`edwingedeomme-png/paperasse---FRA-DOM`) mais sans contenu analysé.

### 1.1 YassineAta/paperasse-tn — Tunisie : **mort** (gelé depuis 6 mois)

| Attribut | Valeur | Source |
|---|---|---|
| Repo | https://github.com/YassineAta/paperasse-tn | API GitHub |
| Description | « Skills Claude pour la paperasse tunisienne — freelancer, dev, jeune entrepreneur. Fork TN du repo paperasse (FR). » | API GitHub |
| Licence | **MIT** + disclaimer juridique non-MIT dans le fichier LICENSE (exige vérification JORT avant usage contraignant ; `[REQUIRES MANUAL LEGAL VERIFICATION]` doit être confirmé) | `LICENSE` (raw) |
| Activité | créé **2026-05-10 22:57**, dernier push **2026-05-10 23:23** → **26 minutes de vie, zéro commit depuis 6 mois**, 1 étoile, 0 fork → **projet mort** | API GitHub |
| Langue | SKILL.md/references en **anglais**, documents à produire en français (« because the RNE clerk reads French ») | README |
| Taille | 49 fichiers, **3 skills** | API GitHub |

Les 3 skills (noms en arabe translittéré) :

| Skill | Rôle | Contenu vérifié |
|---|---|---|
| `mo7aseb` | Comptable TN (IRPP, IS, TVA, CNSS, forfaitaire vs réel, facturation) | `references/` : cnss.md, irpp.md, patente.md, regime-forfaitaire.md, suarl.md, tva-tn.md |
| `bct-shield` | Conformité change BCT (circulaires, comptes devises, EOR Deel/Remote, Diwana) | `references/` : bct-circulaires.md, compte-devises.md, diwana.md, eor-platforms.md |
| `3adel-ichhad` | Notaire TN (Code des sociétés, statuts SUARL, RNE, **codes NAT**) | `references/` : code-societes.md, nomenclature-nat.md, rne.md, statuts-suarl-clauses.md |

Ce qui a été adapté par rapport au FR (vérifié dans l'arbre + README) :

1. **Remplacement total des référentiels** : plus rien du PCG/SIREN/INSEE ; à la place des `references/*.md` thématiques TN et des **`data/*.json` structurés** (`irpp_brackets.json`, `cnss_classes.json`, `nat_codes.json`, `bct_circulars.json`, `diwana_tariffs.json`, `output_formats.json`).
2. **Audit de sources centralisé** : `data/sources.json` = registre où « chaque loi/circulaire/seuil cité DOIT apparaître avec URL vérifiable + `last_checked` + statut ; périmé > 90 jours = re-check ». Champs `official_url` / `url` / `secondary_url`, statuts `verified` / `partially_verified`, notes avec les valeurs chiffrées.
3. **Triple fact-check** : marqueurs `[src: <url ou JORT N°-YYYY>]` (vérifié à la date `last_checked`), `[REQUIRES MANUAL LEGAL VERIFICATION]`, et distinction « annoncé » vs « en vigueur » (ex. dérégulation change annoncée déc. 2025 mais décrets non publiés au JORT).
4. **Harnais d'évals réutilisé de l'amont** : `evals/run_evals.py` « adapté de romainsimon/paperasse (MIT), réutilisé sous les mêmes termes » ; cas golden par skill en YAML (`evals/cases/*.yaml`) + `evals/check_sources.py` (contrôle des sources) + `evals/config.yaml`.
5. **Anchoring réglementaire** : refuse de rédiger une clause d'objet sans **code NAT** (nomenclature INS alignée NACE Rev.2), avec sous-ensemble NAT curaté tech (sections 62, 63, 70, 74, 85) et combinaisons recommandées par profil.
6. Mention de « missions ba7ath » dans sources.json (60 et 59 URLs auditées lors d'une seule nuit de travail) → la méthodo est compatible avec un **audit de sources automatisé**.

⚠️ Attention : le projet étant mort, ses données (barème IRPP 2026, plafonds forfaitaire) ne sont plus tenues à jour — à traiter comme **instantané mai 2026**.

### 1.2 Atelya-be/paperasse-be — Belgique : **actif**, MIT, 31 skills

| Attribut | Valeur | Source |
|---|---|---|
| Repo | https://github.com/Atelya-be/paperasse-be | API GitHub |
| Éditeur | [Atelya](https://atelya.be) (signalé dans le README) | README |
| Licence | **MIT** | API GitHub |
| Activité | créé 2026-06-22, dernier push **2026-11-29** (3 jours avant la date de cette recherche) → **actif** ; 2 étoiles, 0 fork, 112 fichiers | API GitHub |
| Multilinguisme | FR · NL · DE · EN, répond dans la langue de l'utilisateur (3 langues officielles BE + EN) | README + skills |

**Les 31 skills** (liste complète vérifiée dans l'arbre Git) : `accountant-be`, `admin-documents-be`, `bailiff-be`, `cashflow-be`, `compliance-calendar-be`, `condo-manager-be`, `cybersecurity-be`, `e-invoicing-be`, `employment-law-be`, `enterprise-onboarding-be`, `export-be`, `fundraising-be`, `gdpr-dpa-be`, `insurance-be`, `legal-traceability-be`, `mobility-be`, `nonprofit-be`, `notary-be`, `planning-law-be`, `property-journey-be`, `public-procurement-be`, `real-estate-agent-be`, `self-employed-social-be`, `small-business-vat-be`, `statutory-auditor-be`, `subsidies-be`, `sustainability-be`, `tax-advisor-be`, `tax-inspector-be`, `tenancy-be`, `vat-decision-be`.

Approche d'adaptation juridictionnelle BE (vérifiée) :

1. **Glossaire de correspondance quadrilingue** : `terminology/glossary.md` = tables FR | NL | DE | EN par domaine (comptabilité, fiscalité sociétés, fiscalité particuliers, TVA, droit des sociétés). Exemples de paires : PCMN = MAR (Minimumindeling), ISOC = VenB = Körperschaftsteuer, ATN = VAA (Benefit in kind), Avertissement-extrait de rôle = Aanslagbiljet = Steuerbescheid, CSA 2019 = WVV. Ce fichier est **l'équivalent exact de la « table de correspondance FR/BE » demandée** ; pour le Sénégal il faudrait un glossaire FR-france ↔ FR-sénégal (PCG ↔ SYSCOHADA, SIREN ↔ NINEA/RCCM, IS ↔ IS 30 %, Urssaf ↔ IPRES/CNSS, Ldpf ↔ CGI 2025…).
2. **Nettoyage de l'amont plutôt que forçage** : `accountant-be/data/README.md` indique explicitement que « les scripts français hérités de l'amont (FEC, SIREN/SIRET, PCG, Factur-X et jeux de données INSEE/DVF) **ont été retirés** : ils ne correspondent pas au cadre belge ». Principe : ne pas transporter des référentiels France dans un fork, les supprimer et remplacer par des références locales conformes (PEPPOL pour la facturation BE).
3. **Skill transversal de traçabilité juridique** (`legal-traceability-be/SKILL.md`) : registre de décision par recommandation (Objet / Faits / Champ géographique [fédéral, BXL, Flandre, Wallonie] / Référence / Date de vérification et d'effet / Conclusion / Risque / Revue pro), règles de sûreté (ne jamais citer une règle régionale sans région ; ne pas chiffrer sans date de référence ; « À confirmer » en fin de réponse sensible). Transposable tel quel au Sénégal avec le champ « champ géographique » réduit mais le « champ de compétence » juridique (fédéral ↔ OHADA/national/régional SN).
4. **Découplage en verticale locale** : chaque règle régionale (3 régimes de bail wallon/flamand/bruxellois) est modélisée dans le skill comme un trio explicite — c'est l'équivalent à faire pour le Sénégal = un seul régime mais avec **zones de compétence** (droit national, droit OHADA uniforme, règlements UEMOA/BCEAO, droit local foncier).
5. Skill métier « décision » (`vat-decision-be`) : traitement TVA « fondé sur les faits et preuves » — pattern utile pour TVA 18 % SN (quand CGU vs TVA, etc.).
6. Pas de `data/` central au niveau racine (contrairement au FR et TN) : les données vivent par skill (`accountant-be/data/`), réservées aux données locales non versionnées. Le repo BE est plus « conseil » (moins de JSON de barèmes que le TN).

### 1.3 Ce qu'on peut réutiliser comme méthodologie d'adaptation (synthèse)

1. **Un dossier = un skill** avec `SKILL.md` court + `references/*.md` lourds + `data/*.json` de barèmes + `templates/` + `evals/` (pattern des 3 repos).
2. **Glossaire de correspondance FR-source → FR-cible** (`terminology/glossary.md` du BE) : première brique à écrire pour SN (PCG↔SYSCOHADA, NINEA/RCCM↔SIREN, Ordre ↔ IPRES/CNSS…).
3. **Registre de sources** (`data/sources.json` du TN) : chaque chiffre cité → URL officielle + `last_checked` + statut + règle de péremption 90 jours + script de contrôle (`check_sources.py`). **C'est la brique la plus précieuse pour le Sénégal** où les sources bougent chaque loi de finances.
4. **Marqueurs de confiance** (TN) : `[src:]` / `[REQUIRES MANUAL LEGAL VERIFICATION]` + distinction « annoncé/en vigueur » (extrêmement pertinent au Sénégal : lois votées ≠ décrets d'application publiés).
5. **Registre de décision + règle « À confirmer »** (BE, `legal-traceability-be`) pour toute réponse chiffrée.
6. **Évals golden** (TN/FR) : cas YAML avec réponses attendues, exécutable sans LLM (`run_evals.py` MIT réutilisable).
7. **Suppression explicite des référentiels France** (BE) plutôt que cohabitation.
8. Modélisation explicite des **niveaux de droit** (BE régional ↔ SN : national / OHADA / UEMOA-CEDEAO).
9. Skill métier « registre » type NAT (TN) ↔ équivalent SN : **codes d'activité NINEA/OSIRIS** (à curater comme les NAT si exposés — voir §3).

---

## 2. SOURCES JURIDIQUES SÉNÉGAL ACCESSIBLES MACHINE

### 2.1 Journal officiel

| Source | État au 02/12/2026 | Preuve |
|---|---|---|
| **journoff.gouv.sn** (JO du Sénégal, Imprimerie nationale) | **INJOIGNABLE depuis notre point de mesure** : DNS ne résout plus (journoff.gouv.sn et www.journoff.gouv.sn → `getent` vide, HTTP 000). Un ancien index de moteur de recherche montre un formulaire par n°/mois/année remontant aux années 2000 — mais le site lui-même ne répond plus ici. **À re-tester depuis Dakar.** | DNS + curl depuis notre serveur ; index résiduel de moteur de recherche |
| **JORADP** | ⚠️ Confusion probable dans le brief : **JORADP = Journal Officiel de la République Algérienne** (https://www.joradp.dz/, site du SGG algérien, très bon et PDF téléchargeables). Ce n'est **pas** une source sénégalaise. | https://www.joradp.dz/HFR/Index.htm |
| Alternatives JO | Primature publie lois et règlements (ex. page CGI : https://primature.sn/publications/lois-et-reglements/code-general-des-impots). Pas d'archive JO complète en texte trouvée ailleurs. | page primature extraite |

**Verdict JO : trou majeur.** Pas d'archive JO sénégalaise en texte machine-lisible identifiée et accessible depuis l'étranger au 02/12/2026.

### 2.2 Portail législatif type LegiFrance ?

| Candidat | État | Preuve |
|---|---|---|
| **LEGISENE / legisene.gouv.sn / legisenegal** | **N'existe pas** (DNS vide pour legisene.gouv.sn et www.legisene.gouv.sn ; aucune trace fiable au-delà du bruit moteur). | DNS + curl |
| **legi.sn** (non officiel) | **Le meilleur candidat de fait.** Titre : « Legi.sn — La référence du droit sénégalais » ; méta : « l'intégralité du droit sénégalais et OHADA. Constitution, codes, lois, décrets, jurisprudence et annuaire des avocats, en accès public gratuit ». Contenu vérifié sur https://legi.sn/legislation : **Constitution (114 articles, maj 22/01/2001)** + **62 codes consolidés « article par article et tenus à jour de leurs modifications »** (Code du travail 462 articles maj 03/09/2026 ; Code de la sécurité sociale 326 articles maj 03/09/2026 ; codes civil, pénal, famille, fiscal…) + actes uniformes OHADA + flux de textes (lois/décrets/conventions) paginé sur app.legi.sn (17 pages vues). Contact public : contact@legi.sn. **Caution** : bannière « Contenu de l'application en phase de test et validation » répétée ×6 ; **l'éditeur n'est pas identifié publiquement** (pas de mentions légales vues) → valider la source avant d'en faire la colonne vertébrale d'un skill. Format : HTML article par article (pas d'API publique documentée). | page extraite (64 939 caractères) + HTML home + DNS |
| Primature | Publications « Lois et règlements » (rubrique existante, PDF). | https://primature.sn/publications/lois-et-reglements/code-general-des-impots |

### 2.3 Codes consolidés sur sites non officiels

- **droit-afrique.com** — portail reconnu de codes consolidés africains (la page Wikipédia indique qu'il édite « la version officielle du code des impôts » de plusieurs pays) : https://fr.wikipedia.org/wiki/Droit-Afrique.com . **Mais www.droit-afrique.com répond HTTP 403 (page « 🐴 403 Forbidden ») même dans un navigateur réel depuis notre point de mesure** → hostile au scraping automisé, à manipuler manuellement ou via autre réseau. Page pays : https://www.droit-afrique.com/senegal/ .
- **wikivorce** — faux ami vérifié : https://divorce.wikivorce.com/ est un site **britannique** d'entraide divorce (social enterprise UK). **Aucun rapport avec le Sénégal** ; à retirer de la liste de sources SN.
- **legi.sn** — voir §2.2, c'est le « site non officiel de codes consolidés » le plus complet trouvé.

### 2.4 Jurisprudence

- **juricaf.org** (projet AHJUCAF, soutenu par l'OIF) — **vérifié en direct** : recherche avancée multi-champs (contenu d'arrêt, N° d'affaire, URN:LEX, ECLI, parties, dates…), facettes par pays. Comptes affichés sur la page recherche avancée : **Sénégal 11 580 arrêts**, OHADA **1 323**, CEDEAO 113, UEMOA 95, CEMAC 120, CADHP 272, CEDH 8 684… Les arrêts Sénégal portent des URL stables du type `https://juricaf.org/arret/SENEGAL-COURSUPREME-20120619-11` (exemple cité par Cairn.info : https://droit.cairn.info/revue-revue-de-lersuma-2021-2-page-195 ). Format : HTML, pas d'API documentée. Base de jurisprudence **francophone la plus riche pour le Sénégal**.
  - Sur les sigles du brief : **« CADCAM », « CACJ », « CECADJ » n'existent pas dans juricaf ni ailleurs** (recherches vides). Les juridictions communautaires réellement présentes : **CCJA-OHADA** (Abidjan) et son **Centre d'Arbitrage**, Cour de justice **CEDEAO**, Cour de justice **CEMAC**, Cour de justice **UEMOA**, **CADHP** (cour africaine des droits de l'homme) + cours suprêmes nationales. Les sigles du brief sont probablement des déformations de CCJA/CEDEAO.
- **biblio.ohada.org** (Bibliothèque Numérique OHADA, catalogue PMB) — vérifié : sections **Actes Uniformes**, Règlements, **Jurisprudence (Arrêts / Ordonnances / Avis)**, thématiques (procédures collectives, arbitrage, sociétés, sûretés, droit comptable, coopératives…), JO OHADA, Recueils de jurisprudence CCJA, revues ERSUMA. Recherche simple/prédéfinie/multi-critères/mots-clés. Bibliothèques dédiées : SPO, CCJA, ERSUMA, CNC-OHADA. URL : https://biblio.ohada.org/
- **ohada.org** (site officiel) — actif (actualités déc. 2026), met en avant le **fichier régional RCCM en ligne** : https://rccm.ohada.org/ (annoncé par https://www.ohada.org/ page d'accueil, section « RCCM - OHADA »).

### 2.5 Fiscal — DGID

Le domaine demandé `dgid.gouv.sn` **n'existe pas** (DNS vide) ; l'ancien `impotsetdomaines.gouv.sn` (IP 41.82.206.10) **redirige vers https://www.dgid.sn/** (HTTP 200, nouveau site WordPress, sous le MEFP). Vérifié sur https://www.dgid.sn/loi-reglement :

- **Code général des impôts — édition 2025** : https://www.dgid.sn/storage/docs/CGI-2025.pdf — **PDF texte natif VÉRIFIÉ** (téléchargé, 8,1 Mo, `pdftotext` extrait le texte proprement) : en-tête « SENEGAL – CGI annoté **Janvier 2025** », « Loi n° 2012-31 du 31 décembre 2012 portant Code général des Impôts », liste des textes modificatifs (LFR 2014, lois 2015-06, 2015-20…), mention **« Ce code ne contient que du droit positif, les dispositions abrogées ne sont pas incluses »** → **année de consolidation : janvier 2025, version annotée, droit positif**. Réponse directe à la question « quelle année de consolidation ? ».
- **Archive** : CGI édition **2019** : https://www.dgid.sn/storage/docs/CGI-2019.pdf
- **Lois de finances** : page ressources dédiée https://www.dgid.sn/ressources?cat=loi-finances (rendue côté JS ; la liste des PDF n'apparaît pas dans le HTML brut — à extraire en navigateur ou via le Centre de ressources https://www.dgid.sn/ressources).
- **Barèmes en tables HTML sur la page** (machine-extractables) : IR 7 tranches (0 % → 43 % >50 M), CGF par loyer brut, IS 30 %, IMF 0,5 % (plaf. 5 M), **TVA 18 %**, CFCE 3 %, CFPE 5 %, CGU 5 %/2 %, CEL (15 %/20 %/1 %), et **mesures fiscales récentes référencées** (Loi 2025-17 : jeux de hasard 20 %, taxe transferts d'argent 0,5 % plaf. 2 000 F, tabac 100 %… ; LFI 2025 : taxes additionnelles alcools).
- **Foncier/domains** (bonus) : **Loi 76-66 Code du Domaine de l'État** PDF + **version consolidée** (https://www.dgid.sn/storage/docs/Loi%20n%C2%B076-66%20%20%20remplace.pdf), Loi 64-46 domaine national, **Guides des procédures cadastrales et domaniales en DOCX** (texte extractible).
- Écosystème fiscal numérique : plateforme **SENTAX** (télédéclaration, ouverte aux CME1/CME2/CPR le 30/09/2026), **SenTimbre** (timbre fiscal en ligne, 22/07/2026), paiement via Max It Orange, rapport dépenses fiscales 2023 (PDF).

### 2.6 OHADA — résumé

- **Actes uniformes** : téléchargeables/consultables via biblio.ohada.org (rubrique « Actes Uniformes ») ; texte commenté/annoté 2025 signalé dans la bibliothèque.
- **Jurisprudence CCJA** : biblio.ohada.org (Arrêts/Ordonnances/Avis) **et** juricaf.org (fonds OHADA : 1 323 décisions).
- **RCCM régional OHADA** : https://rccm.ohada.org/ annoncé par ohada.org mais **injoignable au 02/12/2026 depuis notre point de mesure** (301 puis timeout curl ; navigation navigateur en timeout). À re-tester depuis Dakar.

---

## 3. OPEN DATA SÉNÉGAL

| Source | État | Preuve |
|---|---|---|
| **Portail national d'open data** | **AUCUN portail national vivant identifié.** L'ancien `data.senegalouvert.sn` (initiative « Sénégal Ouvert ») **ne résout plus** (DNS vide) et n'a pas de replacement trouvé sous gouv.sn. Les recherches « open data Sénégal » côté moteur n'ont remonté que du bruit. → Trou assumé, à confirmer localement. | DNS + curl + recherches |
| **Registre du commerce (RCCM)** | **Consultable en ligne, pas d'API publique documentée** : **SEN'INFOGREFFE** https://seninfogreffe.sn/Home/searchDenomination — recherche d'entreprise par dénomination, colonnes affichées : N° RCCM Formalité, N° RCCM Entreprise, Nom commercial/Dénomination sociale, NINEA, Forme juridique. Portail riche (formes juridiques OHADA complètes : SA, SARL, SUARL, SAS, GIE, suc­coursale…), + **Liste des notaires** (https://www.seninfogreffe.sn/Notaire, emails @notaires.sn) ; snippet moteur : « Seninfogreffe est une initiative du Mini[stère de la Justice] ». Note technique : certificat SSL sans chaîne complète côté urllib (curl/navigateur OK) → scrapping possible mais fragile. | pages extraites + snippets |
| **Annuaire NINEA** | **e-NINEA (ANSD)** https://e-ninea.ansd.sn/ — **« Consulter l'annuaire NINEA : vérifiez la validité d'un numéro NINEA, un RCCM ou une raison sociale »**, consultation publique gratuite, résultats instantanés, données officielles ANSD (sous tutelle MEFP). C'est l'équivalent SN le plus proche d'une « base Sirene » exposée — mais en **recherche unitaire web**, pas d'export/API documenté. La page décrit aussi immatriculation/modification/duplicata/correction en ligne. | page extraite |
| **ANSD (statistiques)** | Producteur officiel de statistiques (RGPH, comptes nationaux…) ; publications plutôt PDF/rapports. Le portail e-NINEA est la brique la plus « machine » de l'ANSD trouvée. | https://e-ninea.ansd.sn/ |

---

## 4. DATASETS EXISTANTS (GitHub)

Recherche API GitHub du 02/12/2026 (`SYSCOHADA`, `OHADA plan comptable`) — tous les repos listés ci-dessous ont été résolus par l'API (nom, description, licence SPDX, dernier push) :

| Repo | Description | Licence | Dernier push | Utilité SN |
|---|---|---|---|---|
| https://github.com/Dahkenangnon/ohadakit | « OHADA/SYSCOHADA accounting chart of accounts » | **Apache-2.0** | 2026-05-10 | ★ plan comptable machine-lisible propre |
| https://github.com/arnoldkouya/syscohada-skill | « Skill pour agents IA dédié à la comptabilité SYSCOHADA/OHADA : plan comptable complet, imputation, contrôle… » | **MIT** | 2026-11-18 | ★★★ **skill IA existant, directement concurrent/complément** |
| https://github.com/tsalach-ventures/syscohada-assistant | « Plugin Claude : assistant comptable SYSCOHADA révisé pour les 17 États OHADA (plan comptable, écritures…) » | **MIT** | 2026-11-09 | ★★★ idem, écosystème Claude |
| https://github.com/arnoldkouya/plan-comptable-syscohada | « Bibliothèque PHP complète du Plan Comptable SYSCOHADA » | **MIT** | 2026-04-01 | structure de comptes exploitable |
| https://github.com/merditshikangala43-alt/Syscohada- | « Plan comptable SYSCOHADA révisé en **données ouvertes** + outils TVA RDC » | **MIT** | 2026-09-23 | données ouvertes + outils par pays |
| https://github.com/codelabbj/owodesk-plan-comptable | « Plan Comptable OHADA : page unique recherchable, 148 comptes avec définitions et exemples » | (aucune) | 2026-09-25 | à demander une licence avant réutilisation |
| https://github.com/supermalang/plan-comptable-ohada-2016 | (plan comptable 2016) | (aucune) | 2025-09-17 | version 2016 |
| https://github.com/cameroun/l10n_cm_syscohada | « Plan comptable OHADA dans Odoo 8.0 » | **GPL-2.0** | 2014 (vieux) | preuve de faisabilité ERP |
| https://github.com/ericzile/Syscohada ; https://github.com/dionou1984/plan-comptable-ohada ; https://github.com/Achaz91/plan_comptable_ohada ; 4EverWeb3/syscohada ; Dak6000/SYSCOHADA ; Mamadou-AnakhameNgom/syscohada ; Fadelion/syscohada_pipeline ; feaststech-maker/syscohada-cm (BSL-1.0) ; ndongfatima1-dot/plateform-syscohada | divers plans/plateformes, souvent sans licence, 0-1 étoile | var. | var. | masse documentaire, qualité inégale |

⚠️ **Le SYSCOHADA révisé (2017) reste un texte protégé** (OHADA/Conseil des comptes) : les datasets GitHub facilitent le **plan de comptes** mais le texte intégral de l'AUDCIF vient de biblio.ohada.org. Aucun « dataset SYSCOHADA » officiel JSON/CSV n'existe ; tout est rétro-ingénierie communautaire (souvent sans licence → risque juridique à traiter par le glossaire/dataset interne plutôt que par fork).

Bonus droit SN sur GitHub : l'org **https://github.com/senegalouvert** (ex-producteur du portail open data) maintient « annuaire-sites-publics-senegal » (MIT, https://github.com/senegalouvert/annuaire-sites-publics-senegal) — utile pour cartographier les sites publics SN. Aucun repo « code des impôts Sénégal » trouvé via `q="code des impôts" senegal`.

---

## 5. ÉCOSYSTÈME LEGAL-TECH SÉNÉGALAIS

| Acteur | Quoi | Preuve |
|---|---|---|
| **XAADI** (https://www.xaadi.legal/) | **LegalTech + EdTech sénégalaise** : juriste IA « Mr EZAN » (réponses instantanées « basées sur le droit sénégalais », **français / wolof / anglais**, 24/7), **génération de documents légaux** (contrats, mises en demeure, procurations ; export PDF/Word ; signature électronique), annuaire d'avocats/notaires/huissiers vérifiés, consultations en ligne, **XAADI Academy** (cours : droit OHADA, droit du travail, fiscal, codes sénégalais essentiels, démarches administratives). Tarifs : 1 000 FCFA/mois (5 questions), 4 900 FCFA/mois (illimité + génération). **Caution actualisée (02/12/2026, re-test)** : la mention « Rejoindre la liste d'attente » a disparu — **commercialisation active**, offres souscriptibles en ligne (« Choisir Tambali », abonnement Japandal). Le statut concurrent doit être re-vérifié à chaque livraison du pack (et idéalement testé par questions pièges avant toute affirmation comparative). Société : **EZAN CONSULTING & Co**, fondateur Serigne Saliou Mbacké Ezan (juriste droit public + ingénieur), LinkedIn : https://sn.linkedin.com/company/ezan-consulting-co , Instagram : https://www.instagram.com/ezanconsulting/ | site extrait (6 757 car.) + LinkedIn/Instagram |
| **APIX-SA / investinsenegal.sn** | **Guichet unique officiel** de création d'entreprise et d'accompagnement investisseurs (création d'entreprise, régimes incitatifs, zones économiques, Guide de l'Investisseur PDF janv. 2026) : https://investinsenegal.sn/services/creation-dentreprise/ | page extraite |
| **e-senegal.sn** | **Guichet unique des démarches administratives** (annonce officielle mars 2026 via la page Facebook Vie Publique Sénégal) : premiers services = **casier judiciaire, certificat de nationalité, autorisation de visite**. Site vivant mais **SPA JavaScript** (texte non extractible en statique ; titre « E-Sénégal » vérifié en navigateur) → interaction nécessaire, pas de données ouvertes. | https://e-senegal.sn/ (navigateur) + https://www.facebook.com/ViePubliqueSenegal/videos/4344380972500693/ |
| **DGID numérique** | SENTAX (télédéclaration), SenTimbre, paiement Max It : la télédéclaration est machine-consommable côté administration, pas côté tiers. | https://www.dgid.sn/ |
| **Ordre des Avocats du Sénégal** | Annuaire public des avocats (tableau de l'ordre, téléphones) : https://www.ordredesavocats.sn/annuaire_avocats — annuaire professionnel consultable. | page moteur vérifiée |
| **SEN'INFOGREFFE** | (voir §3) registres + notaires — initiative rattachée au ministère de la Justice. | seninfogreffe.sn |
| Contexte institutionnel | Article Agence Ecofin (26/01/2026) « Sénégal : la justice à l'ère du numérique, entre ambition et méfiance » (discours de la Garde des Sceaux sur numérique + IA en justice) : https://www.agenceecofin.com/actualites-numerique/2601-135161-senegal-la-justice-a-l-ere-du-numerique-entre-ambition-et-mefiance (article non extractible depuis notre point : anti-bot — titre/date vérifiés par moteur). | moteur + URL |
| Piste non vérifiée | « **Fout Law** » (profil LinkedIn d'un ingénieur logiciel basé au Sénégal, https://sn.linkedin.com/in/talla-mbaye-83b54b194) — une entité « Fout Law » semble exister côté dev juridique mais aucune page publique fiable trouvée → à investiguer avant de citer. | LinkedIn |

**Conclusion §5 : le terrain est occupé côté « assistant IA juridique » par XAADI (FR/wolof/EN + génération de documents = quasi le même produit qu'un pack paperasse-SN), côté « démarches » par APIX/e-senegal/DGID. La différenciation possible d'un pack de skills open-source : transparence des sources (méthodo TN/BE), données machine-lisibles documentées, et coût zéro.**

---

## 6. FORUMS & COMMUNAUTÉS À MINER

| Nom | URL | Type | Statut de vérification |
|---|---|---|---|
| **Forum Seneweb** | https://www.seneweb.com/forum | Forum généraliste sénégalais (le media n°1 SN), rubrique « FORUM » dans le menu principal — discussions pratiques (dont démarches, entreprises, droits) | **vérifié** (menu du site extrait le 02/12/2026) |
| **r/Senegal** | https://www.reddit.com/r/Senegal/ | Subreddit actif (posts 2026 vérifiés) ; questions pratiques de vie/droit/fiscalité SN en FR/EN — accessible via l'API publique Reddit (JSON), attention aux quotas | **vérifié** (posts datés 2026 dans les résultats) |
| **LinkedIn XAADI / EZAN Consulting** | https://sn.linkedin.com/company/ezan-consulting-co | Page société de la principale legaltech SN (contenus pédagogiques juridiques) | **vérifié** |
| **XAADI Academy** | https://www.xaadi.legal/ | Cours structurés de droit SN/OHADA (programmes visibles sur la page) — mine de « pratique réelle vulgarisée » | **vérifié** (page extraite) |
| **Groupes Facebook de juristes/avocats sénégalais** | (recherche interne Facebook nécessaire — non listés sans URL vérifiée) | C'est là que se trouve la pratique réelle (baux, foncier, mariage, succession) ; la contenus FB est derrière login → à miner manuellement ou via l'API Graph d'un compte | non vérifié individuellement — **ne rien inventer** |
| **Canal Telegram / WhatsApp juridiques SN** | (non vérifiés) | Très utilisés au Sénégal mais fermés/privés ; aucune URL publique fiable trouvée | non vérifié |
| **juricaf / biblio.ohada / ERSUMA** | voir §2 | Communauté professionnelle (analyses de jurisprudence, revues) — pas un forum mais source de pratique argumentée | **vérifié** |

Principe appliqué : **aucun nom de groupe FB/Telegram inventé** — seuls les canaux vérifiés sont listés avec URL.

---

## 7. VERDICT DISPONIBILITÉ (conclusion principale)

Légende : ✅ oui = textes/referentiels machine-lisibles accessibles ; 🟡 partiel = disponible mais PDF/formulaire web sans API ; ❌ non = PDF scanné introuvable / données fermées / rien.

| Domaine | Machine-lisible ? | Meilleur lien | Détail et trous |
|---|---|---|---|
| **Fiscal** | 🟡 **PARTIEL (bon)** | https://www.dgid.sn/loi-reglement | **CGI 2025 en PDF TEXTE NATIF** (consolidation **janv. 2025**, annotée, droit positif — vérifié par extraction). CGI 2019 en archive. Lois de finances : page ressources côté JS (extraction navigateur nécessaire). Barèmes courants en **tables HTML** (IR, TVA 18 %, IS 30 %, CGU, CEL, mesures Loi 2025-17). ❌ Pas d'API, pas d'open data fiscal, pas de BOFIP équivalent (commentaires administratifs dispersés en brochures PDF). |
| **Comptable** | 🟡→✅ **PARTIEL/oui via communautaire** | https://github.com/Dahkenangnon/ohadakit (Apache-2.0) + https://github.com/arnoldkouya/syscohada-skill (MIT) | Plan comptable SYSCOHADA révisé **disponible en données structurées via GitHub** (plusieurs repos licenciés MIT/Apache). Texte intégral AUDCIF : PDF via biblio.ohada.org. ❌ Pas de dataset officiel OHADA JSON/CSV ; rétro-ingénierie communautaire (qualité à auditer). |
| **Sociétés (OHADA + national)** | 🟡 **PARTIEL** | https://legi.sn/legislation (codes) + https://biblio.ohada.org (actes uniformes) | Actes uniformes OHADA (sociétés, sûretés, arbitrage…) en PDF via la bibliothèque OHADA ; 62 codes SN consolidés en **HTML article par article** sur legi.sn (non officiel, « phase de test »). Registres : RCCM consultable sur seninfogreffe.sn + NINEA sur e-ninea.ansd.sn (**formulaires web, pas d'API**). ❌ rccm.ohada.org injoignable depuis l'étranger. |
| **Famille** | 🟡 **PARTIEL** | https://legi.sn/legislation (Code de la famille parmi les 62 codes) | Code de la famille consolidé en HTML sur legi.sn ; sinon texte via JO (injoignable) ou compilations (droit-afrique : 403 anti-bot). ❌ Pas de jurisprudence famille structurée au-delà de juricaf (HTML), pas de statuts/données (mariage, succession) en open data. |
| **Immobilier / foncier** | 🟡 **PARTIEL (faible)** | https://www.dgid.sn/loi-reglement | Loi 76-66 Code du Domaine de l'État **en version consolidée PDF** + Loi 64-46 + **guides cadastraux/domanaux en DOCX** (tout extractible). DGID communique sur le « cadastre digital ». ❌ **Aucune donnée foncière ouverte** (titres, cadastre public) ; registre foncier non exposé ; prix/DVF équivalent inexistant. |
| **État civil** | ❌ **NON (données)** | https://e-senegal.sn/ (démarches) | Démarches numériques lancées (casier judiciaire, certificat de nationalité sur e-senegal.sn) mais **AUCUNE donnée état civil ouverte** ; registres municipaux non exposés ; pas d'API publique documentée. Textes de l'état civil accessibles seulement via legi.sn/JO. |
| **Jurisprudence** (transverse) | 🟡 **PARTIEL (riche)** | https://juricaf.org/ | **11 580 arrêts Sénégal** + 1 323 OHADA + CEDEAO/UEMOA/CEMAC/CADHP, recherche avancée (URN:LEX/ECLI), HTML. CCJA via biblio.ohada.org. ❌ Pas d'API officielle, couverture non exhaustive (cours suprêmes historiques ; post-réforme 2024-2025 Cour de cassation/Conseil d'État à vérifier dans le fonds). |
| **JO / textes officiels bruts** | ❌ **NON (pour l'instant)** | (aucun vivant trouvé) | journoff.gouv.sn injoignable depuis l'étranger ; pas de portail type LegiFrance (LEGISENE inexistant). Le droit positif se reconstruit via legi.sn (non officiel) + primature.sn + dgid.sn. **Le plus gros trou du projet.** |

### Synthèse honnête des trous

1. **Le Journal officiel sénégalais est le maillon manquant** : sans archive JO en texte, la chaîne « texte voté → publié → en vigueur » n'est pas vérifiable en machine. Tout pack paperasse-SN devra soit dépendre de legi.sn (non officiel, phase de test), soitOCRiser des PDF, soit attendre une source officielle.
2. **Fiscal = la seule matière avec une consolidation officielle récente en texte natif** (CGI 2025 DGID). C'est la base la plus sûre pour un premier skill « comptable/fiscaliste SN ».
3. **Comptabilité OHADA = déjà couverte par des datasets communautaires licenciés** (MIT/Apache) — ne pas réinventer, auditer et fork/attribuer.
4. **Registres (RCCM, NINEA)** : consultation unitaire oui, API/export non → un skill peut **vérifier une entreprise** mais pas construire une base de marché.
5. **Famille, immobilier, état civil** : essentiellement textes (legi.sn) + jurisprudence (juricaf) ; les **données** (statistiques, registres) n'existent pas en ouvert. S'y limiter à des skills « expliquer la procédure + rédiger l'acte + pointer la démarche en ligne » (modèle e-senegal.sn/APIX), jamais « calculer sur données ».
6. **Pratique réelle** : à miner dans Seneweb forum, r/Senegal et les groupes Facebook/Telegram **sans citer d'URL non vérifiée**.

---

## Notes de méthode

- GitHub : API `repos`, `git/trees?recursive=1`, fichiers bruts `raw.githubusercontent.com` (README, LICENSE, glossary.md, sources.json, SKILL.md) — 02/12/2026.
- Sites publics : extraction HTML/texte (web_extract), tests DNS (`getent`) et HTTP (`curl -L`), et navigateur réel (Chromium) pour les sites anti-bot/JS (droit-afrique.com, e-senegal.sn, rccm.ohada.org).
- PDF CGI : téléchargé et testé avec `pdftotext` (poppler) → texte natif confirmé.
- Limites : (a) point de mesure hors Sénégal (voir tête de document) ; (b) moteur de recherche bruité → certains écosystèmes (Facebook, Telegram) restent à explorer manuellement ; (c) legi.sn et XAADI sont des acteurs privés — pas de garantie de pérennité.
