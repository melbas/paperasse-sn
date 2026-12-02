# Exemples pratiques — sorties RÉELLES des scripts (2026-12-02)

Chaque scénario est exécuté par les scripts du pack (règle absolue : jamais un calcul mental). Les divergences ouvertes apparaissent dans les sorties (deux scénarios d'enregistrement, divergence 2e acompte...).

## 1. IRPP — cadre à Dakar, 12 000 000 FCFA de salaire brut annuel
```
=== IRPP SN — barème annuel [TEXTE CGI art. 173, loi 2022-19] (éd. janv. 2025) ===
Salaire brut annuel                :    12 000 000 FCFA
Abattement 30 % (plafond 900,000 F) [TEXTE art. 168] :       900 000 FCFA
Revenu net imposable               :    11 100 000 FCFA
Arrondi millier inférieur (art. 173):    11 100 000 FCFA
--- SÉQUENCE DE CALCUL (barème progressif annuel) ---
            0 →        630 000 ×    0 % =             0 FCFA
      630 000 →        870 000 ×   20 % =       174 000 FCFA
    1 500 000 →      2 500 000 ×   30 % =       750 000 FCFA
    4 000 000 →      4 000 000 ×   35 % =     1 400 000 FCFA
    8 000 000 →      3 100 000 ×   37 % =     1 147 000 FCFA
IRPP annuel dû                     :     3 471 000 FCFA
IRPP mensuel (retenue indicat.)    :       289 250 FCFA

Limites : impôt sur les revenus ; CFCE 3 % employeur non incluse ; retenues spécifiques (logement, véhicules) non traitées ici.
```

## 2. CGU — consultant indépendant, 48 000 000 FCFA de CA TTC services
```
=== CGU SN — petits entrepreneurs [TEXTE CGI art. 134-147] (éd. janv. 2025) ===
CA TTC annuel (services)           :    48 000 000 FCFA
CGU = CA TTC × 5 %              :     2 400 000 FCFA
Acomptes 1/3 [TEXTE art. 144]      :       800 000 FCFA × 2 (mars, mai) + solde 800 000
Déclaration annuelle : 28-29 fév. (calendrier DGID) = avant le 1er mars (texte art. 147).
Option pour le réel : avant le 31 janvier, totale et irrévocable [TEXTE art. 138].
La CGU remplace : IR-BIC, impôt du minimum fiscal, CEL, TVA, CFCE, licence boissons.
```

## 3. IS+IMF — SARL au réel : CA HT 120 M, résultat fiscal 15 M, impôt N-1 = 3 M
```
=== IS SN — taux 30 % [TEXTE CGI art. 36] — IMF [TEXTE art. 40] (éd. janv. 2025) ===
CA HT de l'exercice                :   120 000 000 FCFA
Résultat fiscal                    :    15 000 000 FCFA
IS théorique = résultat × 30 %     :     4 500 000 FCFA
IMF = 0,5 % × CA, plafond 5,000,000 :       600 000 FCFA
  ⚠ plancher 500 k annoncé par guide APIX uniquement [NON VÉRIFIÉ au texte] — divergence ouverte n°3
Minimum dû = max(IS, IMF) (IS)    :     4 500 000 FCFA
Acomptes 1/3 × impôt N-1 (3 000 000) :     1 000 000 FCFA chacun
  1er acompte : 15 premiers jours de février [TEXTE art. 214]
  2e acompte  : 31 mars (calendrier DGID) ⚠ vs 30 avril (art. 214) — divergence ouverte n°2 → conseil : 31 mars (date la plus contraignante)
  solde 15 juin          :     2 500 000 FCFA
Déclaration annuelle : 30 avril.
```

## 4. CEL-VA — entreprise au réel : VA 90 M sur CA 100 M (plafond 70 % appliqué)
```
=== CEL SN (ex-patente) [TEXTE CGI art. 329-339] (éd. janv. 2025) ===
VA N-1 : 90 000 000 FCFA — CA N-1 : 100 000 000 FCFA
  VA plafonnée à 70 % du CA → assiette retenue : 70 000 000 FCFA
CEL-VA = assiette × 1 % (art. 337)   =       700 000 FCFA
CEL-VA due                           =       700 000 FCFA
⚠ échéance CEL-VA : [NON VÉRIFIÉ] (absente du calendrier DGID extrait).
Année de création : non exigible ; due intégralement l'année de cessation (art. 338).
```

## 5. Redressement — complément IS 2 M, 6 mois de retard, pénalité de base
```
=== Sanctions SN [TEXTE CGI art. 665, 671] (éd. janv. 2025) ===
Complément d'impôt                 :     2 000 000 FCFA
Intérêts de retard : 5 % + 0.5 %/mois × 6 mois = 160000 →       160 000 FCFA [TEXTE art. 665]
Pénalité base (25 %) [TEXTE art. 671]  :       500 000 FCFA
TOTAL à payer (complément+intérêts+pénalité) :     2 660 000 FCFA
Contentieux : commissions SUPPRIMÉES (LFI 2025) → recours hiérarchique ministre/DG DGID sous 2 mois [TEXTE art. 707-708].
```

## 6. Succession — TF 40 M : veuve + 3 enfants
```
=== Succession — Code de la famille SN (loi 72-61 du 12/06/1972) [TEXTE] ===
Masse successorale :    40 000 000 FCFA — 1 veuve(s), 3 enfant(s), tiers : rien
Veuve(s) : ¼ MAX (art. 530) = 10 000 000 FCFA
Enfants : parts ÉGALES PAR TÊTE (art. 520) — 30 000 000 FCFA / 3 = 10 000 000 FCFA chacun
  (aucune double part garçon/fille dans le code)
--- LIMITES ---
[PRATIQUE] des partages coutumiers/religieux coexistent : le code n'est pas la seule réalité des familles.
Réserve héréditaire : 2/3 pour les descendants (art. 504) ; testament : olographe / acte public / mystique (art. 716).
Mutation par décès avant vente : jugement d'héridité obligatoire ; droits : pratique 1 % + fixe [PRATIQUE] vs CGI 2013 art. 472 3 %/10 % [NON TRANCHÉ].
```

## 7. Succession polygame — 60 M : 2 veuves + 4 enfants
```
=== Succession — Code de la famille SN (loi 72-61 du 12/06/1972) [TEXTE] ===
Masse successorale :    60 000 000 FCFA — 2 veuve(s), 4 enfant(s), tiers : rien
Veuve(s) : ¼ MAX (art. 530) = 15 000 000 FCFA → 7 500 000 par veuve (parts égales par tête, art. 529)
Enfants : parts ÉGALES PAR TÊTE (art. 520) — 45 000 000 FCFA / 4 = 11 250 000 FCFA chacun
  (aucune double part garçon/fille dans le code)
--- LIMITES ---
[PRATIQUE] des partages coutumiers/religieux coexistent : le code n'est pas la seule réalité des familles.
Réserve héréditaire : 2/3 pour les descendants (art. 504) ; testament : olographe / acte public / mystique (art. 716).
Mutation par décès avant vente : jugement d'héridité obligatoire ; droits : pratique 1 % + fixe [PRATIQUE] vs CGI 2013 art. 472 3 %/10 % [NON TRANCHÉ].
```

## 8. Vente terrain titré Dakar — 50 M (acquis 20 M) : deux scénarios d'enregistrement
```
=== Vente immobilière SN — terrain TITRÉ (TF) ===
Prix de vente :    50 000 000 FCFA — prix d'acquisition cédant : 20 000 000 FCFA
Plus-value cédant (art. 556-560 [TEXTE]) : prix − acquisition×1,20 (frais forfaitaires 20 %) = 26 000 000 → taxe 10 % = 2 600 000 FCFA (payée à l'enregistrement — formalité refusée si non payée)
--- ENREGISTREMENT : DIVERGENCE OUVERTE N°1 — DEUX SCÉNARIOS (jamais un seul) ---
  Scénario 10 % (CGI 2013 art. 472 [TEXTE 2013]) :     5 000 000 FCFA
  Scénario 5 % (APIX 2026 [PRATIQUE]) :     2 500 000 FCFA
  ⚠ LFR 2026 modifie les droits fonciers (décret 2026-2416, validité contestée) → [BLOQUÉ pour un chiffrage unique tant que non consolidé]
Publicité foncière : 1 % =       500 000 FCFA
--- FRAIS NOTARIAUX [PRATIQUE — tarif officiel introuvable, décret 2006-1366 en 404] ---
  Fourchette 1 % : honoraires 500 000 + TVA 18 % (90 000) = 590 000 FCFA
  Fourchette 2 % : honoraires 1 000 000 + TVA 18 % (180 000) = 1 180 000 FCFA
--- CHECKLIST OBLIGATOIRE (arnaque foncière = risque n°1) ---
TF (titre foncier) obligatoire — une délibération de conseil rural ne se vend PAS (droit d'usage seulement)
→ EDR (état des droits et obligations, en ligne : DGID-digitale) → NICAD → notaire + séquestre → certificat d'urbanisme
→ vérification au BUREAU DU CADASTRE (aucun portail public de vérification TF en ligne n'existe)
```
