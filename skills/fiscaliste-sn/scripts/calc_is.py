#!/usr/bin/env python3
"""calc_is.py — IS + IMF sénégalais avec acomptes (CGI art. 36, 40, 214).

Affiche la séquence complète. Divergence ouverte n°2 (2e acompte 31 mars vs 30 avril)
affichée : la date la plus contraignante est conseillée.
Usage : calc_is.py <CA_HT_N> <resultat_fiscal_N> <impot_du_N-1>
"""
import json, sys, os
def F(n) -> str:
    return f"{n:,.0f}".replace(",", " ")

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "baremes-2026.json")
with open(DATA, encoding="utf-8") as f:
    B = json.load(f)

def main() -> None:
    if len(sys.argv) != 4:
        print("usage : calc_is.py <CA_HT_annee> <resultat_fiscal_annee> <impot_annee_precedente>")
        sys.exit(1)
    ca, res, imp_n1 = (int(float(x)) for x in sys.argv[1:4])
    i = B["is"]
    taux = i["taux"]
    imf = i["imf"]

    print("=== IS SN — taux 30 % [TEXTE CGI art. 36] — IMF [TEXTE art. 40] (éd. janv. 2025) ===")
    is_theo = int(res * taux)
    print(f"CA HT de l'exercice                : {F(ca):>13} FCFA")
    print(f"Résultat fiscal                    : {F(res):>13} FCFA")
    print(f"IS théorique = résultat × 30 %     : {F(is_theo):>13} FCFA")
    imf_calc = min(int(ca * imf["taux_ca"]), imf["plafond"])
    print(f"IMF = 0,5 % × CA, plafond {imf['plafond']:,} : {F(imf_calc):>13} FCFA")
    if imf["plancher"] is None:
        print("  ⚠ plancher 500 k annoncé par guide APIX uniquement [NON VÉRIFIÉ au texte] — divergence ouverte n°3")
    due = max(is_theo, imf_calc)
    moteur = "IS" if is_theo >= imf_calc else "IMF"
    print(f"Minimum dû = max(IS, IMF) ({moteur})    : {F(due):>13} FCFA")
    ac = imp_n1 // 3  # tiers exact
    print(f"Acomptes 1/3 × impôt N-1 ({F(imp_n1)}) : {F(ac):>13} FCFA chacun")
    print(f"  1er acompte : 15 premiers jours de février [TEXTE art. 214]")
    print(f"  2e acompte  : 31 mars (calendrier DGID) ⚠ vs 30 avril (art. 214) — divergence ouverte n°2 → conseil : 31 mars (date la plus contraignante)")
    solde = due - 2 * ac
    print(f"  solde 15 juin          : {F(solde):>13} FCFA")
    print(f"Déclaration annuelle : 30 avril.")
    if imf_calc > is_theo:
        print("  ⚠ IMF supérieure à l'IS (résultat faible/déficit) : l'IMF est due même en déficit (art. 38).")

if __name__ == "__main__":
    main()
