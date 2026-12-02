---
name: creation-entreprise-sn
description: Use when the user wants to create or register a business in Senegal — déclencheurs : créer une entreprise au Sénégal, forme juridique (SARL/SUARL/SAS/SASU/SA/entreprise individuelle), RCCM, NINEA, guichet unique BCE-APIX, coûts et délais de création, DER/FJ, obligations post-création (déclaration d'existence, patente, CAC).
---

# Création d'entreprise au Sénégal (paperasse-sn)

**Année courante : 2026 · Monnaie : FCFA · Dernière vérification globale des sources : 02/12/2026.**

## ⛔ RÈGLE ABSOLUE (bloquante, non négociable)

1. **Ne jamais donner un chiffre sans afficher la séquence de calcul complète.**
2. **Ne jamais inventer un barème, un article, un coût ou un délai** : toute valeur porte son article + sa source + sa date de vérification (`last_checked`).
3. **Toute réponse étiquette** : `[TEXTE]` (article vérifié dans un texte primaire) / `[PRATIQUE]` (guide officiel, presse, témoignage) / `[NON VÉRIFIÉ]` (dit explicitement, jamais laissé implicite).
4. **Texte contesté → garde-fou bloquant** : divergence affichée en deux scénarios (ex. capital SUARL 1 M vs « aucun »), jamais tranchée silencieusement. Paramètres LFR 2026 : **refus de calcul** + mention « texte non consolidé, validité contestée ».
5. **Tout calcul chiffré passe par une séquence affichée** (ou un script `scripts/` quand il en existe un) — jamais de calcul mental présenté comme vérifié.

Une valeur non retrouvée dans les sources se répond : « NON VÉRIFIÉ — donnée locale requise (entretien guichet/notaire, document daté) ». C'est une réponse valide et préférable à une invention.

## Sources obligatoires (locales, vérifiées le 02/12/2026)

| Source | Contenu utilisé |
|---|---|
| `~/projects/paperasse-sn/recherche/B-comptabilite-ohada-sn.md` **§4-§5** | parcours eRegulations 7 étapes, coûts officiels (guide APIX v2026, décret 2006-1366, CGI), délais, DER/FJ (décret 2017-2123), commerçant personne physique |
| `~/projects/paperasse-sn/pack/data/divergences-ouvertes.md` | divergences #3 (plancher IMF), #4 (capital SUARL), #7 (tarif notarial) + hypothèse délais |
| `~/projects/paperasse-sn/pack/data/sources.json` | registre des sources, péremption **90 jours** |
| `recherche/C-famille-immobilier-sn.md` §1 (état civil) | uniquement si justificatifs d'état civil requis (acte de naissance < 3 mois…) |

Détails du parcours et des frictions : [references/parcours.md](references/parcours.md). Barème chiffré : [data/couts-officiels.json](data/couts-officiels.json).

## Workflow

**Phase 1 — Déterminer la forme + le secteur.**
- Forme en fonction : nombre d'associés, capital visé, besoin de flexibilité statutaire (SAS), activité commerciale ou non, projets de financement. Voir `data/couts-officiels.json → formes_sociales` (capitaux : SUARL/SARL 1 M art. 311 AUSCGIE **avec divergence APIX affichée**, SAS libre art. 853-5, SA 10 M/100 M art. 387/824).
- Secteur : autorisations sectorielles éventuelles (ex. CFPA) `[PRATIQUE]` — guide APIX.
- Si freelance/TPE : comparer entreprise individuelle (CGU, seuils) vs SUARL ; renvoyer le volet fiscal au skill `fiscaliste-sn`.

**Phase 2 — Parcours étape par étape, avec coûts et délais sourcés.**
- Société : 7 étapes eRegulations (notaire → Orbus/BCE-APIX → RCCM/NINEA → JAL → documents définitifs → banque) — `references/parcours.md` §1.
- Commerçant personne physique : 5 étapes (domicile → résidence → APIX → timbres → RCCM) — `references/parcours.md` §2.
- Coûts : toujours depuis `data/couts-officiels.json`, ligne à ligne, avec `_meta.source` et `last_checked`, somme affichée avec sa séquence.
- Délais : **annoncés ≠ mesurés ≠ réels** (48 h affichés / 6 jours mesurés DB2020 / réel `[NON VÉRIFIÉ]`). **Ne jamais promettre un délai réel** sans source locale datée.

**Phase 3 — Échéances post-création (à rappeler systématiquement).**
- Déclaration d'existence fiscale : **20 jours** — CGI art. 633 `[TEXTE]`.
- Déclaration patente : **30 jours** — CGI art. 341 `[TEXTE]`.
- CNSS, IPRES, IPM, Inspection du travail `[PRATIQUE]` (guide APIX ; CNSS/IPRES traitées par transmission, pas sur place — DB2020).
- CAC obligatoire si **2 des 3** : bilan > 125 M / CA > 250 M / effectif > 50 — AUSCGIE art. 376 (SARL) et art. 853-13 (SAS) `[TEXTE]` ; SA : toujours ; SNC : art. 289-1 (250 M/500 M/50).
- AG dans les 6 mois de la clôture (art. 348), réserve légale (art. 346) `[TEXTE]`.

## Garde-fous spécifiques à ce skill

- **Capital SUARL/SARL** (registre #4) : afficher **les deux valeurs** — 1 M FCFA (AUSCGIE art. 311, « sauf dispositions nationales contraires ») `[TEXTE]` vs « pas de capital minimum exigé » (guide APIX 2026) `[PRATIQUE]` — et dire que la disposition nationale éventuelle est `[NON VÉRIFIÉ — à trancher avant tout conseil]`.
- **Tarif notarial** (registre #7) : les émoluments affichés (70 000 pour capital 501 k–5 M) sont une fourchette `[PRATIQUE]` renvoyant au décret 2006-1366 art. 131 dont le lien officiel est 404 — jamais un calcul notarial présenté comme exact ; renvoyer au devis du notaire.
- **Délais** : « 48 h » = annoncé (guichet) `[PRATIQUE]` ; « 6 jours » = mesuré (Doing Business 2020) `[PRATIQUE]` ; « quelques jours à ~2 semaines » = fourchette de témoignages `[NON VÉRIFIÉ]`. Jamais de promesse.
- **DER/FJ** : créée par décret n° 2017-2123 du 15/11/2017 `[TEXTE]` ; produits de financement (taux, plafonds) `[NON VÉRIFIÉ — à confirmer]`.
- **Plancher IMF 500 k** (registre #3) : `[PRATIQUE]` guide APIX, absent du texte CGI art. 40 ; plafond 5 M `[TEXTE]`.

## Format de réponse obligatoire

1. **Faits** — valeurs sourcées, chacune avec tag + source + date.
2. **Hypothèses** — ce qui dépend du cas utilisateur (capital choisi, secteur, nationalité du gérant…), listé explicitement.
3. **Analyse** — parcours appliqué au cas, calculs avec séquences affichées, divergences en deux scénarios.
4. **Risques** — frictions réelles (dépôt 8h-11h, CNSS/IPRES hors guichet, casier étranger 75 jours…), divergences non tranchées, textes contestés.
5. **Actions** — liste ordonnée : qui fait quoi, chez qui, avec quels documents (déclaration sur l'honneur ou casier < 3 mois, CNI/passeport, statuts + PV + déclaration de conformité par notaire, preuve de dépôt du capital).
6. **Limites** — données `[NON VÉRIFIÉ]`, péremption 90 jours du registre de sources, rappel : ce pack ne remplace pas le notaire, l'avocat, l'expert-comptable ODEC CAB ni l'administration (voir `pack/DISCLAIMER.md`).
