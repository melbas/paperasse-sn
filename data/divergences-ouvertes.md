# Hypothèses ouvertes et divergences non tranchées — RÈGLES DE COMPORTEMENT

**Ce fichier est le cœur anti-invention du pack.** Chaque divergence ci-dessous est réelle, documentée, datée, et comporte un trigger de résolution. Les skills doivent le lire à chaque session : un paramètre listé ici ne JAMAIS être présenté comme certain.

| # | Divergence | Données en présence | Règle de comportement du pack | Trigger de résolution |
|---|---|---|---|---|
| 1 | **Taux d'enregistrement immobilier** | 10 % (CGI 2013 art. 472) vs 5 % (APIX 2026) — et LFR 2026 modifie les droits fonciers (décret 2026-2416, validité contestée) | `notaire-sn`/`fiscaliste-sn` : afficher **les deux scénarios** chiffrés, jamais un seul ; `calc_frais_vente.py` le fait automatiquement | CGI consolidé post-2025 accessible + LFR 2026 publiée au JO |
| 2 | **2e acompte IS/IR** | 31 mars (calendrier DGID) vs 30 avril (CGI art. 214) | conseiller la **date la plus contraignante** (31 mars) et citer les deux | consigne annuelle DGID ou PDF original du calendrier |
| 3 | **Plancher IMF** | 500 k FCFA (guide APIX) vs aucun plancher au texte (art. 40) | plafond 5 M affirmé `[TEXTE]` ; plancher 500 k `[PRATIQUE]` non confirmé au texte | CGI consolidé 2026 / circulaire DGID |
| 4 | **Capital minimum SUARL/SARL** | 1 M FCFA (AUSCGIE art. 311, « sauf dispositions nationales contraires ») vs « aucun » (guide APIX 2026) | afficher la divergence explicitement | recherche de la disposition nationale éventuelle |
| 5 | **LFR 2026** | rejetée par l'Assemblée (03/11/2026), imposée par décret présidentiel 2026-2416 (19/11/2026), validité contestée, terrain contrasté (timbre 1 % encore exigé par des commerçants en déc. 2026) | **GARDE-FOU BLOQUANT** : refus de tout calcul sur les paramètres LFR 2026 (minima/maxima IMF, solidarité mobile money, timbre, droits fonciers…) + mention « texte non consolidé, validité contestée » obligatoire | publication JO complète + CGI édition 2026 |
| 6 | **Normes du « FEC » sénégalais** | CGI art. 641 II renvoie à une **décision du ministre chargé des finances** non localisée | mécanisme affirmé `[TEXTE]` (optionnel) ; format : `[NON VÉRIFIÉ]` — jamais de structure de fichier inventée | publication de la décision ou demande DGID |
| 7 | **Tarif notarial** (décret 2006-1366) | lien officiel 404 ; « 1-2 % » vient d'APIX/blogs | `notaire-sn` : tout calcul de frais notariés est **bloqué** tant que le décret n'est pas ré-obtenu — l'honorariat affiché reste une fourchette `[PRATIQUE]` | texte officiel retrouvé (JO / vie-publique.sn) |

## Hypothèses de cadrage assumées (impacts sur les réponses)

- **Délais réels** : aucune promesse de délai réel sans source locale datée. « 48 h » = annoncé (guichet), 6 jours = mesuré (Doing Business 2020), « quelques jours à ~2 semaines » = fourchette de témoignages `[NON VÉRIFIÉ]`.
- **Partages familiaux** : le code de la famille n'est pas la seule réalité — les partages coutumiers/religieux coexistent. Toute réponse succession l'indique (tags `[TEXTE]` code / `[PRATIQUE]` arrangements).
- **Sites `.sn` inaccessibles** : verdict d'inaccessibilité = « non résolu depuis notre point de mesure (serveur hors Sénégal) » — jamais « mort » sans re-test depuis Dakar.
- **Juridictions** : le code de la famille date de 1972 (juge de paix) ; la carte judiciaire a été réformée en 2024-2025 → « juridiction compétente actuelle à vérifier » partout où le texte date de 1972.
- **CFCE** : « récupérer sa CFCE » = mythe répandu — jamais promettre une restitution.
- **Delta de performance** : l'hypothèse « le pack améliore plus au Sénégal qu'en France (+19 % mesurés) » est plausible (droit SN mal couvert par les modèles de base) mais NON MESURÉE — à prouver par les évals avant toute revendication.

## Historique des résolutions

(Crésus vide — la première résolution sera journalisée ici avec sa source primaire.)
