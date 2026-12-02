# Paperasse SN 🇸🇳

**FR** · Skills pour agents IA spécialisés dans la paperasse sénégalaise : fiscalité, comptabilité OHADA, création d'entreprise, droit de la famille et immobilier.
Adaptation sénégalaise de [paperasse](https://github.com/romainsimon/paperasse) (Romain Simon, MIT) — même doctrine, même structure, contenu entièrement réécrit sur le droit positif sénégalais, **chaque valeur tracée vers son texte primaire**.

> ⚠️ **Ce pack n'est pas un conseil juridique.** Il prépare des dossiers et des calculs ; il ne remplace pas l'avocat, le notaire, l'expert-comptable ODEC CAB ni l'administration. Voir [DISCLAIMER.md](DISCLAIMER.md).

---

## La Règle Absolue (en tête de chaque skill)

1. Ne jamais donner un chiffre sans afficher la séquence de calcul complète.
2. Ne jamais inventer un barème, un article, un coût ou un délai : toute valeur porte son article + sa source + sa date de vérification.
3. Toute réponse étiquette : `[TEXTE]` (article vérifié dans un texte primaire) / `[PRATIQUE]` (presse, guide, témoignage) / `[NON VÉRIFIÉ]` (dit explicitement).
4. Texte contesté → **garde-fou bloquant** : refus de calcul (ex. LFR 2026), deux scénarios affichés (ex. taux d'enregistrement 10 % vs 5 %).
5. Pour tout calcul chiffré, utiliser les scripts (`skills/*/scripts/`), pas un calcul mental.

## Les skills (lot 1 + lot 2)

| Skill | Métier | Ce qu'il fait |
|---|---|---|
| **`fiscaliste-sn`** | Fiscaliste entreprises | IRPP, CGU, IS/IMF, TVA/précompte, CEL/patente, sanctions, calendrier DGID ; scripts de calcul déterministes ; alerte LFR 2026 |
| **`comptable-sn`** | Comptable OHADA | Plan SYSCOHADA révisé (dataset tracé), 2 systèmes (pas 3), états financiers + TAF, « FEC » art. 641 II (optionnel) |
| **`creation-entreprise-sn`** | Création d'entreprise | Parcours RCCM/NINEA/BCE-APIX/DER-FJ, coûts officiels, délais annoncés vs réels, seuils CAC |
| **`notaire-sn`** | Notaire (assistant) | Successions (parts art. 520, 529-532), foncier (TF/EDR/NICAD + checklist anti-arnaque), calculateur frais — bloqué tant que les taux ne sont pas tranchés |
| **`traceabilite-juridique-sn`** | Transverse | Journal de décision, règles « à confirmer », niveau de droit cité (OHADA/national/UEMOA/pratique) |

## Les hypothèses documentées (à lire AVANT usage)

- [data/divergences-ouvertes.md](data/divergences-ouvertes.md) — les 7 divergences non tranchées (taux 10 %/5 %, 2e acompte IS, plancher IMF, capital SUARL, LFR 2026…), leur trigger de résolution et la règle de comportement de chaque skill.
- [data/sources.json](data/sources.json) — registre des sources avec `last_checked` et **péremption 90 jours** ; point de mesure des tests affiché (serveur hors Sénégal : re-tester les `.sn` depuis Dakar).

## Installation (Claude Code)

```bash
git clone https://github.com/melbas/paperasse-sn
# copier chaque dossier de skills/ dans ~/.claude/skills/ (copies réelles, pas de symlinks)
cp -r paperasse-sn/skills/fiscaliste-sn ~/.claude/skills/
```

Chaque skill est autonome (zip-able) : SKILL.md + data/ + references/ + scripts/ + evals/.

## Exemples pratiques (sorties réelles des scripts)

Voir [examples/](examples/) — chaque scénario est calculé par les scripts, jamais à la main :
cadre Dakar 12 M de salaire · consultant CGU 48 M · SARL réelle 120 M (IS + IMF + acomptes) · vente terrain titré Dakar 50 M (deux scénarios d'enregistrement) · succession TF 40 M (veuve + 3 enfants) · SARL seuils CAC · redressement IS 2 M (intérêts + pénalités) · questions pièges (réponses NON VÉRIFIÉ).

## Documentation embarquée

[docs/](docs/) — les 4 annexes de recherche auditées (A fiscal, B OHADA, C famille/immobilier, D écosystème) + le journal des corrections. C'est la base documentaire des skills — tout est dans le repo, aucune référence externe.

## Évals

[evals/](evals/README.md) — scénarios + assertions chiffrées sourcées. Les scripts sont testés par assertions exécutées (`make test` ou `evals/run_checks.py`). Les évals LLM (avec/sans skill, juge LLM) sont décrites dans chaque `evals/evals.json` — à runner avec votre infrastructure.

## Maintenance (l'engagement)

Une loi de finances par an (~2 semaines de curation : barèmes JSON millésimés), un registre de sources à péremption 90 jours, une alerte LFR si crise (celle de 2026 : décret présidentiel après rejet parlementaire). Les millésimes passés sont figés par copies — un `git diff` montre ce que la LF a changé.

## Contribute

Toute PR doit : citer un texte primaire pour chaque valeur ajoutée, étiqueter TEXTE/PRATIQUE/NON VÉRIFIÉ, mettre à jour `data/sources.json`, et passer `evals/run_checks.py`.

## Licence

MIT — voir [LICENSE](LICENSE) (notice amont paperasse conservée).
