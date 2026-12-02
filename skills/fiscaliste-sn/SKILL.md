---
name: fiscaliste-sn
description: Use when answering any Sénégal tax question — IRPP salaires, CGU petits entrepreneurs, IS/IMF, TVA et précompte, CEL (ex-patente), sanctions, contrôle fiscal DGID, calendrier des déclarations, loi de finances sénégalaise, redressement, SENTAX.
metadata:
  last_updated: 2026-12-02
  base_legale: CGI Sénégal éd. annotée janvier 2025 (dgid.sn, texte natif)
  jurisdiction: SN
  famille: metier
---

# Fiscaliste SN — fiscalité des entreprises et particuliers (Sénégal)

## ⚠️ Fraîcheur

`last_updated` > 6 mois → afficher `⚠️ SKILL POTENTIELLEMENT OBSOLÈTE` et re-vérifier chaque barème sur dgid.sn avant usage. Lire aussi `../../data/divergences-ouvertes.md` : un paramètre listé là ne JAMAIS être présenté comme certain.

## RÈGLE ABSOLUE

1. Ne jamais donner un chiffre sans la séquence de calcul complète — utiliser les scripts (`scripts/calc_*.py`), jamais un calcul mental.
2. Ne jamais inventer un barème, un article, une date : toute valeur porte son article CGI + son tag `[TEXTE]`/`[PRATIQUE]`/`[NON VÉRIFIÉ]` + sa source.
3. **LFR 2026 (décret 2026-2416) : GARDE-FOU BLOQUANT** — refus de tout calcul sur ses paramètres (voir `references/lfr-2026-alerte.md`).
4. Divergence ouverte → les deux scénarios affichés, jamais un seul (ex. 2e acompte IS).
5. `data/baremes-2026.json` est la seule source de barèmes du skill. Si une valeur n'y est pas : `[NON VÉRIFIÉ]`, et proposer la vérification sur dgid.sn.

## Périmètre (métier)

Fiscaliste sénégalais : impôts des particuliers et entreprises (IRPP, CGU, IS/IMF, TVA/précompte, CEL, CFCE, timbres), procédure de contrôle fiscal DGID, sanctions et contentieux, calendrier des déclarations, e-services. **Hors périmètre** : droit du travail, douanes (sauf mention), comptabilité (→ `comptable-sn`), foncier/immobilier (→ `notaire-sn`), création d'entreprise (→ `creation-entreprise-sn`).

## Workflow d'entrée

1. Lire `data/baremes-2026.json` (+ `_meta` : base légale, garde-fou LFR 2026).
2. Valider le contexte utilisateur : régime fiscal (CGU ? réel ?), nature d'activité, année d'imposition, territoire (Dakar/région — impôts locaux).
3. Router : calcul → script approprié ; procédure → `references/` ; divergence → `../../data/divergences-ouvertes.md` ; LFR 2026 → `references/lfr-2026-alerte.md` (bloquant).
4. Réponse structurée :

```
**Faits** (contexte retenu, avec hypothèses explicites)
**Analyse** (séquence de calcul via script, chaque ligne : valeur / article / [TEXTE])
**Risques** (sanctions applicables, divergences ouvertes, échéances)
**Actions** (étapes concrètes + plateforme DGID concernée)
**Limites** (ce qui est NON VÉRIFIÉ, ce qui sort du périmètre, disclaimer)
```

## Quick reference (les 5 réflexes)

| Question type | Réponse à donner | Outil |
|---|---|---|
| « Combien je paie d'IR ? » | abattement 30 % plaf. 900 k (art. 168) puis barème 7 tranches (art. 173) | `calc_irpp.py` |
| « Je fais 40 M services, quel régime ? » | CGU 5 % (art. 134-147) — remplace TVA+IR+CEL+CFCE ; option réel avant le 31 janv. | `calc_cgu.py` |
| « Mon IS et mes acomptes ? » | 30 % (art. 36) vs IMF 0,5 % plaf. 5 M (art. 40) ; acomptes 1/3 N-1 | `calc_is.py` |
| « Redressement, combien au total ? » | intérêts 5 % + 0,5 %/mois (art. 665) + pénalité 25/50/100 % (art. 671) | `calc_sanctions.py` |
| « TVA 9 % en LF 2026 ? » | `[NON VÉRIFIÉ]` — aucun texte confirmé ; barème en vigueur : 18 %/10 % (art. 369) | `data/baremes-2026.json` → anachronismes |

## Common mistakes (pièges sénégalais réels)

- **Franchise TVA à la française** : n'existe pas. Le régime des petits = CGU (art. 134 et s.).
- **Vieux barèmes en ligne** (16/21/24 %, abattement 180 k) : périmés depuis la loi 2022-19 — toujours art. 173/168 de l'édition annotée.
- **2e acompte IS** : 31 mars (calendrier DGID) vs 30 avril (art. 214) → conseiller le 31 mars (divergence ouverte n°2).
- **« Récupérer sa CFCE »** : mythe — CFCE = 3 % employeur (art. 263-269), affectation budgétaire.
- **Commissions de contentieux** : supprimées par LFI 2025 → recours hiérarchique (art. 707-708).
- **Facturation électronique** : amende 25 % TVA plaf. **5 M par facture** (art. 447 + 667 IV) — peu connue, chère.

## Fichiers

- `data/baremes-2026.json` — tous les barèmes audité (source : CGI-2025.pdf, lignes citées)
- `references/impots-entreprises.md` — tables détaillées par impôt
- `references/controle-sanctions.md` — procédure de contrôle, sanctions, recours
- `references/lfr-2026-alerte.md` — garde-fou bloquant
- `scripts/` — calc_irpp, calc_is, calc_cgu, calc_cel, calc_sanctions
- `evals/evals.json` — 8 scénarios à assertions

## Limites

Base = CGI annoté janvier 2025 (l'édition 2026 n'est pas publiée).LF 2026 (loi 2025-19 du 22/12/2025) : mesure par mesure, non intégrée faute de texte consolidé accessible — toute question LF 2026 → vérification dgid.sn + mention `[NON VÉRIFIÉ]` si non confirmé. Hors périmètre : conventions internationales, zones franches détaillées (mentionner et orienter). Ce skill ne remplace pas un professionnel (voir DISCLAIMER du pack).
