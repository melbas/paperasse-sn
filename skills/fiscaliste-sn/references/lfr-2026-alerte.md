# ⚠️ ALERTE LFR 2026 — GARDE-FOU BLOQUANT

**Statut au 02/12/2026 : la loi de finances rectificative 2026 a été REJETÉE par l'Assemblée nationale le 03/11/2026 puis mise en vigueur par décret présidentiel n° 2026-2416 du 19/11/2026.**

- Validité **contestée** ; publication au Journal officiel **partielle** ; exécution demandée « sans délai ».
- Le CGI **édition 2026 n'existe pas encore en ligne** ; la base du pack reste le **CGI annoté janvier 2025**.

## Règle de comportement (obligatoire pour toute réponse du pack)

1. **REFUS de calcul** sur tout paramètre introduit/modifié par la LFR 2026 : message type
   « [BLOQUÉ] Ce paramètre relève de la LFR 2026 (décret 2026-2416), texte non consolidé et de validité contestée — aucun calcul autorisé tant que le texte n'est pas consolidé et publié au JO. »
2. Les paramètres **non touchés** par la LFR 2026 restent calculables sur la base CGI janv. 2025, avec la mention « base CGI éd. janv. 2025 ».
3. Si l'utilisateur insiste : donner l'**information qualitative** listée ci-dessous avec le tag `[NON VÉRIFIÉ — chiffrage impossible]`, jamais un chiffre.

## Mesures annoncées par la LFR 2026 (toutes `[NON VÉRIFIÉ — chiffrage impossible]`)

| Mesure | Ce qu'on sait | Pourquoi bloqué |
|---|---|---|
| Minima/maxima de perception (IMF et assimilés) | « modification des minima et maxima » annoncée | chiffres non consolidés |
| Contribution de solidarité des opérateurs de mobile money | taux annoncés 8-10 % du CA selon sources — **divergents** | jamais vu le texte |
| Timbre 1 % (quittances) | supprimé ≤ 100 000 F espèces **mais encore exigé par des commerçants en déc. 2026** | état d'application contrasté |
| Droits d'enregistrement fonciers | modifications annoncées — **concerne directement la divergence 10 %/5 %** | chiffrage impossible → le simulateur notaire reste bloqué |
| IS réduit -50 % logements sociaux | annoncé | conditions et chiffres non vus |
| Marquage fiscal | annoncé | périmètre non vu |

## Historique

- 03/11/2026 : rejet par l'Assemblée nationale.
- 19/11/2026 : décret présidentiel n° 2026-2416 mettant en vigueur.
- 02/12/2026 : terrain contrasté constaté (timbre), CGI 2026 non publié.

**Dès que le texte est consolidé + publié au JO + CGI 2026 disponible : mettre à jour `data/baremes-2026.json` (nouveau millésime), lever le garde-fou ici, et journaliser dans `../../data/divergences-ouvertes.md` § Historique des résolutions.**
