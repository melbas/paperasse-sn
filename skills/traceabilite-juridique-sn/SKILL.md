---
name: traceabilite-juridique-sn
description: Use when a paperasse-sn skill answers a legal or tax question — ensures every answer carries its source level (OHADA/national/UEMOA/practice), tags, dates, and an audit trail; use when preparing answers for a professional file or when uncertain about a source.
metadata:
  last_updated: 2026-12-02
  jurisdiction: SN
  famille: transverse
---

# Traçabilité juridique SN (transverse)

Le Sénégal a **4 niveaux de droit** — toute réponse du pack cite son niveau :

1. **Acte uniforme OHADA** (AUDCIF, AUSCGIE, AU/DCG…) — biblio.ohada.org
2. **Droit national** (CGI SN, Code de la famille, lois foncières) — texte primaire uniquement (dgid.sn, justice.sec.gouv.sn)
3. **Règles UEMOA/BCEAO**
4. **Pratique locale** — toujours `[PRATIQUE]`, jamais présentée comme droit

## Journal de décision (à produire pour toute réponse vers un dossier professionnel)

```json
{
  "date": "2026-12-02",
  "question": "...",
  "reponse": "...",
  "niveau_droit": "national | ohada | uemoa | pratique",
  "sources": [{"ref": "CGI art. 173", "fichier": "CGI-2025.pdf", "ligne": 4426, "date_verification": "2026-12-02", "tag": "TEXTE"}],
  "divergences_ouvertes_concernees": ["n°1"],
  "hypotheses": ["..."],
  "a_confirmer_avant_action": ["..."]
}
```

## Règles

- Source secondaire (legi.sn, blogs) → **jamais** dans `sources` sans un texte primaire qui la confirme.
- `last_checked` > 90 jours dans `data/sources.json` → source PÉRIMÉE : re-vérifier avant de citer.
- Verdict d'inaccessibilité de site → toujours avec **point de mesure** (serveur hors Sénégal) et invitation à re-tester depuis Dakar.
- Texte contesté (LFR 2026) → garde-fou bloquant, jamais un chiffre.
- Ce qui n'est pas sourcé → `[NON VÉRIFIÉ]` explicite, et proposition de vérification concrète (où, comment).
