#!/usr/bin/env python3
"""calc_irpp.py — IRPP sénégalais (salaires) : barème art. 173 + abattement art. 168.

RÈGLE ABSOLUE paperasse-sn : la séquence de calcul complète est affichée, jamais un
chiffre seul. Base : CGI annoté janvier 2025 (dgid.sn). Année de référence 2026.
Usage : python3 calc_irpp.py <salaire_brut_annuel_FCFA> [autres_revenus_imposables_FCFA]
"""
import json, sys, os
def F(n) -> str:
    return f"{n:,.0f}".replace(",", " ")

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "baremes-2026.json")
with open(DATA, encoding="utf-8") as f:
    B = json.load(f)

def millier_inf(n: int) -> int:
    return (n // 1000) * 1000

def main() -> None:
    if len(sys.argv) < 2:
        print("usage : calc_irpp.py <salaire_brut_annuel> [autres_revenus]")
        sys.exit(1)
    brut = int(float(sys.argv[1]))
    autres = int(float(sys.argv[2])) if len(sys.argv) > 2 else 0

    a = B["irpp"]["abattement_salaires"]
    ref = B["irpp"]["reference"]
    print("=== IRPP SN — barème annuel [TEXTE CGI art. 173, loi 2022-19] (éd. janv. 2025) ===")
    print(f"Salaire brut annuel                : {F(brut):>13} FCFA")
    if autres:
        print(f"Autres revenus imposables          : {F(autres):>13} FCFA")
    abattement = min(int(brut * a["taux"]), a["plafond"])
    print(f"Abattement 30 % (plafond {a['plafond']:,} F) [TEXTE art. 168] : {F(abattement):>13} FCFA")
    net = brut + autres - abattement
    net_arr = millier_inf(net)
    print(f"Revenu net imposable               : {F(net):>13} FCFA")
    print(f"Arrondi millier inférieur (art. 173): {F(net_arr):>13} FCFA")
    print("--- SÉQUENCE DE CALCUL (barème progressif annuel) ---")
    ir = 0
    for t in B["irpp"]["tranches_annuelles"]:
        haut = t["max"] if t["max"] is not None else float("inf")
        if net_arr > t["min"]:
            base = min(net_arr, haut) - t["min"]
            imp = int(base * t["taux"])
            ir += imp
            print(f"  {F(t['min']):>11} → {('%s' % f'{F(base)}' if t['max'] is not None else 'au-delà').rjust(14)} × {t['taux']*100:>4.0f} % = {F(imp):>13} FCFA")
    print(f"IRPP annuel dû                     : {F(ir):>13} FCFA")
    print(f"IRPP mensuel (retenue indicat.)    : {F(ir/12):>13} FCFA")
    print("\nLimites : impôt sur les revenus ; CFCE 3 % employeur non incluse ;",
          "retenues spécifiques (logement, véhicules) non traitées ici.")

if __name__ == "__main__":
    main()
