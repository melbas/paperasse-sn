#!/usr/bin/env python3
"""calc_cel.py — CEL (ex-patente) : VL et VA (CGI art. 329-339).

Modes :
  VL   : calc_cel.py VL <loyer_annuel_locaux_loues|0> <valeur_locative_actif_bilan|0>
  VA   : calc_cel.py VA <valeur_ajoutee_N-1> <CA_N-1> [faibles_marges]
Usage : les quatre paramètres numériques en FCFA.
"""
import json, sys, os
def F(n) -> str:
    return f"{n:,.0f}".replace(",", " ")

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "baremes-2026.json")
with open(DATA, encoding="utf-8") as f:
    B = json.load(f)

def main() -> None:
    c = B["cel"]
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    mode = sys.argv[1].upper()
    print("=== CEL SN (ex-patente) [TEXTE CGI art. 329-339] (éd. janv. 2025) ===")
    if mode == "VL":
        if len(sys.argv) != 4:
            print("usage : calc_cel.py VL <loyer_annuel> <vl_actif_bilan>"); sys.exit(1)
        loyer, actif = int(float(sys.argv[2])), int(float(sys.argv[3]))
        t1, t2 = c["vl"]["taux_locaux_loues"], c["vl"]["taux_actif_bilan"]
        part1, part2 = int(loyer * t1), int(actif * t2)
        print(f"Locaux loués : {F(loyer)} × 15 % (art. 330)     = {F(part1):>13} FCFA")
        print(f"Actif bilan  : {F(actif)} × 20 % (art. 330)     = {F(part2):>13} FCFA")
        print(f"CEL-VL totale                        = {F(part1 + part2):>13} FCFA")
        print("Échéance : 31 janvier (calendrier DGID). CFPB 5 % séparée (art. 294).")
        print(f"⚠ échéance CEL-VA : [NON VÉRIFIÉ] (absente du calendrier DGID extrait) — divergence ouverte.")
    elif mode == "VA":
        if len(sys.argv) not in (4, 5):
            print("usage : calc_cel.py VA <valeur_ajoutee> <CA> [faibles_marges]"); sys.exit(1)
        va, ca = int(float(sys.argv[2])), int(float(sys.argv[3]))
        faible = len(sys.argv) == 5 and sys.argv[4] == "faibles_marges"
        v = c["va"]
        plafond_va = int(ca * v["plafond_assiette_part_ca"])
        va_retenue = min(va, plafond_va)
        cel = int(va_retenue * v["taux"])
        mini = int(ca * (v["minimum_faibles_marges"] if faible else v["minimum_droit_commun"]))
        print(f"VA N-1 : {F(va)} FCFA — CA N-1 : {F(ca)} FCFA")
        if va > plafond_va:
            print(f"  VA plafonnée à 70 % du CA → assiette retenue : {F(plafond_va)} FCFA")
        else:
            print(f"  assiette VA retenue : {F(va_retenue)} FCFA")
        print(f"CEL-VA = assiette × 1 % (art. 337)   = {F(cel):>13} FCFA")
        if cel < mini:
            print(f"  < minimum {'0,075 % (faibles marges, arrêté 011492)' if faible else '0,15 % (droit commun)'} du CA = {F(mini)} → CEL-VA ramenée au minimum")
            cel = mini
        print(f"CEL-VA due                           = {F(cel):>13} FCFA")
        print("⚠ échéance CEL-VA : [NON VÉRIFIÉ] (absente du calendrier DGID extrait).")
        print("Année de création : non exigible ; due intégralement l'année de cessation (art. 338).")
    else:
        print("mode inconnu — usage : VL | VA"); sys.exit(1)

if __name__ == "__main__":
    main()
