#!/usr/bin/env python3
"""calc_frais_vente.py — coûts d'une vente immobilière au Sénégal (titre foncier).

GARDE-FOU : le taux d'enregistrement est une divergence OUVERTE (10 % CGI 2013 art. 472
vs 5 % APIX 2026) + LFR 2026 foncier contesté → le script affiche TOUJOURS LES DEUX
SCÉNARIOS, jamais un seul. Tarif notarial officiel introuvable (décret 2006-1366, 404)
→ fourchette [PRATIQUE] + TVA, jamais un tarif officiel.
Usage : calc_frais_vente.py <prix_vente> <prix_acquisition_cedant> [domanial]
"""
import sys
def F(n) -> str:
    return f"{n:,.0f}".replace(",", " ")

def main() -> None:
    if len(sys.argv) not in (3, 4):
        print(__doc__); sys.exit(1)
    prix, acquis = int(float(sys.argv[1])), int(float(sys.argv[2]))
    domanial = len(sys.argv) == 4 and sys.argv[3] == "domanial"

    print("=== Vente immobilière SN — terrain TITRÉ (TF) ===")
    print(f"Prix de vente : {F(prix):>13} FCFA — prix d'acquisition cédant : {F(acquis)} FCFA")
    pv_base = acquis * 1.20
    pv = max(prix - pv_base, 0)
    taux_pv = 0.15 if domanial else 0.10
    print(f"Plus-value cédant (art. 556-560 [TEXTE]) : prix − acquisition×1,20 (frais forfaitaires 20 %) = {F(pv)} → taxe {taux_pv*100:.0f} % = {F(int(pv*taux_pv))} FCFA (payée à l'enregistrement — formalité refusée si non payée)")

    print("--- ENREGISTREMENT : DIVERGENCE OUVERTE N°1 — DEUX SCÉNARIOS (jamais un seul) ---")
    for taux, source in ((0.10, "CGI 2013 art. 472 [TEXTE 2013]"), (0.05, "APIX 2026 [PRATIQUE]")):
        print(f"  Scénario {taux*100:.0f} % ({source}) : {F(int(prix*taux)):>13} FCFA")
    print("  ⚠ LFR 2026 modifie les droits fonciers (décret 2026-2416, validité contestée) → [BLOQUÉ pour un chiffrage unique tant que non consolidé]")

    pub = int(prix * 0.01)
    print(f"Publicité foncière : 1 % = {F(pub):>13} FCFA")
    print("--- FRAIS NOTARIAUX [PRATIQUE — tarif officiel introuvable, décret 2006-1366 en 404] ---")
    for t in (0.01, 0.02):
        hon = int(prix * t)
        tva = int(hon * 0.18)
        print(f"  Fourchette {t*100:.0f} % : honoraires {F(hon)} + TVA 18 % ({F(tva)}) = {F(hon+tva)} FCFA")

    print("--- CHECKLIST OBLIGATOIRE (arnaque foncière = risque n°1) ---")
    print("TF (titre foncier) obligatoire — une délibération de conseil rural ne se vend PAS (droit d'usage seulement)")
    print("→ EDR (état des droits et obligations, en ligne : DGID-digitale) → NICAD → notaire + séquestre → certificat d'urbanisme")
    print("→ vérification au BUREAU DU CADASTRE (aucun portail public de vérification TF en ligne n'existe)")

if __name__ == "__main__":
    main()
