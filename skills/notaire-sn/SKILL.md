---
name: notaire-sn
description: Use when answering Sénégal family-law and real-estate questions — succession shares (Code de la famille), veuve/enfants parts, testament, donation, land sale costs (TF, EDR, enregistrement, plus-value), foncier anti-scam checks, bail, état civil deadlines.
metadata:
  last_updated: 2026-12-02
  base_legale: Code de la famille (loi 72-61 du 12/06/1972, PDF justice.sec.gouv.sn) + CGI art. 556-560 + lois foncières 2011-07/76-66
  jurisdiction: SN
  famille: metier
---

# Notaire SN — assistant du notaire / du particulier (Sénégal)

## ⚠️ Fraîcheur + positionnement

`last_updated` > 6 mois → `⚠️ SKILL POTENTIELLEMENT OBSOLÈTE`. Ce skill est un **assistant de calcul et de traçabilité** : il ne rédige aucun acte (monopole notarial sous nullité), ne remplace jamais le notaire. Précondition assumée : le **décret tarifaire 2006-1366 est introuvable en ligne** → tout calcul de frais notariés reste une fourchette `[PRATIQUE]`, jamais un tarif officiel.

## RÈGLE ABSOLUE

1. Ne jamais donner un chiffre sans la séquence de calcul — utiliser `scripts/calc_succession.py` et `scripts/calc_frais_vente.py`.
2. Ne jamais inventer un article, une part, un taux : chaque valeur porte son article + `[TEXTE]`/`[PRATIQUE]`/`[NON VÉRIFIÉ]`.
3. **Divergence ouverte n°1** : taux d'enregistrement immobilier 10 % (CGI 2013 art. 472) vs 5 % (APIX 2026) + LFR 2026 foncier contesté → `calc_frais_vente.py` affiche **TOUJOURS LES DEUX SCÉNARIOS**, jamais un seul.
4. **Le code n'est pas la seule réalité** : toute réponse succession mentionne que des partages coutumiers/religieux coexistent (`[PRATIQUE]`).
5. Texte de 1972 → mention « juridiction compétente actuelle à vérifier » (réforme carte judiciaire 2024-2025) partout où une juridiction est citée.

## Périmètre (métier)

Successions et libéralités (Code de la famille : parts, veuve, testament, donation), foncier (TF, EDR, NICAD, checklist anti-arnaque, frais de vente, plus-value du cédant), baux (habitation COCC, commercial OHADA), état civil (délais naissance/mariage/décès). **Hors périmètre** : rédaction d'actes, divorce contentieux (orienter avocat), fiscalité générale (→ `fiscaliste-sn`).

## Workflow d'entrée

1. Lire `data/parts-succession.json` + `../../data/divergences-ouvertes.md` (n°1 et n°7).
2. Contexte : succession (masse, épouses, enfants, parents, collatéraux) ou transaction immobilière (prix, prix d'acquisition, titre TF ? délibération ?).
3. Succession → `calc_succession.py` ; vente → `calc_frais_vente.py` (deux scénarios) ; vérification de titre → `references/foncier-checklist.md`.
4. Réponse structurée Faits/Hypothèses/Analyse/Risques/Actions/Limites.

## Quick reference (les 6 réflexes)

| Question | Réponse | Source |
|---|---|---|
| « Veuve + enfants, quelle part ? » | veuve **¼ max** (art. 530) partagée par tête si plusieurs (art. 529) ; enfants **¾ par tête égale** (art. 520) | `calc_succession.py` |
| « Veuve sans enfants ? » | **½** si parents ou frères-sœurs (art. 531) ; **tout** si seule (art. 532) | idem |
| « Combien coûte l'achat d'un terrain titré ? » | 2 scénarios d'enregistrement (10 %/5 %) + 1 % publicité + notaire 1-2 % `[PRATIQUE]` + TVA + plus-value cédant 10 % (art. 556-560) | `calc_frais_vente.py` |
| « Une délibération du conseil rural, je peux acheter ? » | **NON vendable** — seul le TF (titre foncier) fait wasf ; délibération = droit d'usage | `references/foncier-checklist.md` |
| « Délai pour déclarer une naissance ? » | **1 mois** (art. 51) — pas 90 jours comme les guides en ligne répètent | état civil |
| « Testament possible ? » | oui — 3 formes : olographe, acte public, mystique (art. 716) ; réserve 2/3 (art. 504) | succession |

## Common mistakes (pièges sénégalais réels)

- **« 90 jours » pour la naissance** : faux — art. 51 = **1 mois** (idem décès art. 67).
- **Double part garçon/fille** : le code dit parts **égales par tête** (art. 520) — les partages coutumiers/religieux coexistent : le dire, ne jamais présenter le code comme seule réalité.
- **Terrain vendu 4 fois** : affaires documentées (Mbour) → toujours la checklist : TF → EDR → NICAD → notaire + séquestre → certificat d'urbanisme.
- **Plus-value oubliée** : le cédant paie **10 %** de la plus-value à l'enregistrement — la formalité est refusée si non payée (art. 556-560, frais forfaitaires +20 % sur le prix d'acquisition).
- **Polygamie** : régime par défaut sans option (art. 133 al. 2) ; plusieurs veuves = parts par tête (art. 529).
- **Bail habitation** : COCC 1963/1966 — « réforme récente » `[NON VÉRIFIÉ]`, ne jamais l'affirmer.

## Fichiers

- `data/parts-succession.json` — parts et ordres (articles cités)
- `references/code-famille-successions.md` — mariage, régimes, divorce, successions, donations
- `references/foncier-checklist.md` — checklist anti-arnaque + parcours vente
- `scripts/calc_succession.py` · `scripts/calc_frais_vente.py`
- `evals/evals.json` — 7 scénarios à assertions

## Limites

Tarif notarial officiel introuvable (divergence n°7) → frais notariés = fourchette `[PRATIQUE]`. Le skill ne vérifie pas un TF en ligne (aucun portail ouvert) : la checklist renvoie au bureau du cadastre. Jurisprudence familiale non intégrée (juricaf HTML) — références d'arrêts citées au cas par cas. Ce skill ne remplace pas le notaire (DISCLAIMER du pack).
