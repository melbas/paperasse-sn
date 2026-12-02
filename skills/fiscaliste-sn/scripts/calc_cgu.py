#!/usr/bin/env python3
"""calc_cgu.py — Contribution Globale Unique (petits entrepreneurs, CGI art. 134-147).

Rappel : il n'existe PAS de franchise de TVA à la française au Sénégal — la CGU
remplace IR-BIC, impôt du minimum fiscal, CEL, TVA, CFCE et licence de débits de boissons.
Usage : calc_cgu.py <CA_TTC_annuel> <services|commerce>
"""
import json, sys, os
def F(n) -> str:
    return f"{n:,.0f}".replace(",", " ")

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "baremes-2026.json")
with open(DATA, encoding="utf-8") as f:
    B = json.load(f)

def main() -> None:
    if len(sys.argv) != 3 or sys.argv[2] not in ("services", "commerce"):
        print("usage : calc_cgu.py <CA_TTC_annuel> <services|commerce>")
        sys.exit(1)
    ca = int(float(sys.argv[1]))
    nature = sys.argv[2]
    c = B["cgu"]

    print("=== CGU SN — petits entrepreneurs [TEXTE CGI art. 134-147] (éd. janv. 2025) ===")
    print(f"CA TTC annuel ({nature})           : {F(ca):>13} FCFA")
    if ca > c["seuil_ca_ttc"]:
        print(f"⚠ CA > seuil {c['seuil_ca_ttc']:,} TTC : CGU non éligible — régime réel obligatoire.")
        print("  (l'éligibilité exige un CA resté sous le seuil pendant 3 exercices consécutifs)")
        sys.exit(0)
    taux = c["taux"][nature]
    cgu = int(ca * taux)
    print(f"CGU = CA TTC × {taux*100:.0f} %              : {F(cgu):>13} FCFA")
    mini = c["minima_perception"][nature]
    if cgu < mini:
        print(f"  < minimum de perception {mini:,} [TEXTE art. 141] → CGU ramenée au minimum")
        cgu = mini
    ac = cgu // 3  # tiers exact
    print(f"Acomptes 1/3 [TEXTE art. 144]      : {F(ac):>13} FCFA × 2 (mars, mai) + solde {F(cgu - 2*ac)}")
    print(f"Déclaration annuelle : 28-29 fév. (calendrier DGID) = avant le 1er mars (texte art. 147).")
    print(f"Option pour le réel : avant le 31 janvier, totale et irrévocable [TEXTE art. 138].")
    print("La CGU remplace : IR-BIC, impôt du minimum fiscal, CEL, TVA, CFCE, licence boissons.")

if __name__ == "__main__":
    main()
