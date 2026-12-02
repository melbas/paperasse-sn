#!/usr/bin/env python3
"""calc_sanctions.py — intérêts de retard + pénalités (CGI art. 665, 671).

Usage : calc_sanctions.py <complement_d_impot> <mois_de_retard> <base|aggravee|recedive> [locaux]
"""
import json, sys, os
def F(n) -> str:
    return f"{n:,.0f}".replace(",", " ")

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "baremes-2026.json")
with open(DATA, encoding="utf-8") as f:
    B = json.load(f)

def main() -> None:
    if len(sys.argv) not in (4, 5):
        print(__doc__); sys.exit(1)
    complement, mois = int(float(sys.argv[1])), int(sys.argv[2])
    gravite = sys.argv[3]
    local = len(sys.argv) == 5 and sys.argv[4] == "locaux"
    s = B["sanctions"]
    ir = s["interets_retard"]
    taux_fixe = ir["locaux"] if local else ir["taux_fixe"]
    mensuel = ir["mensuel"]

    pen_taux = {"base": s["penalites"]["base"], "aggravee": s["penalites"]["aggravee"], "recedive": s["penalites"]["recedive"]}.get(gravite)
    if pen_taux is None:
        print("gravité : base | aggravee | recedive"); sys.exit(1)

    print("=== Sanctions SN [TEXTE CGI art. 665, 671] (éd. janv. 2025) ===")
    print(f"Complément d'impôt                 : {F(complement):>13} FCFA")
    interets = int(complement * (taux_fixe + mensuel * mois))
    print(f"Intérêts de retard : {taux_fixe*100:.0f} % + {mensuel*100:.1f} %/mois × {mois} mois = {complement * (taux_fixe + mensuel*mois):.0f} → {F(interets):>13} FCFA [TEXTE art. 665]")
    if local:
        print("  (taux local 10 % : impôts locaux)")
    penal = int(complement * pen_taux)
    print(f"Pénalité {gravite} ({pen_taux*100:.0f} %) [TEXTE art. 671]  : {F(penal):>13} FCFA")
    total = complement + interets + penal
    print(f"TOTAL à payer (complément+intérêts+pénalité) : {F(total):>13} FCFA")
    print(f"Contentieux : commissions SUPPRIMÉES (LFI 2025) → recours hiérarchique ministre/DG DGID sous 2 mois [TEXTE art. 707-708].")

if __name__ == "__main__":
    main()
