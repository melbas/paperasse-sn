#!/usr/bin/env python3
"""calc_succession.py — parts successorales du Code de la famille sénégalais (loi 72-61).

Cas couverts : veuve(s) + enfants ; veuve + parents/collatéraux ; veuve seule.
RÈGLE : les parts affichées sont celles du CODE [TEXTE] — des partages coutumiers/religieux
coexistent [PRATIQUE], toujours le mentionner.
Usage : calc_succession.py <masse_FCFA> <nb_veuves> <nb_enfants> [parents|collateraux|rien]
"""
import sys
def F(n) -> str:
    return f"{n:,.0f}".replace(",", " ")

def main() -> None:
    if len(sys.argv) not in (4, 5):
        print(__doc__); sys.exit(1)
    masse, veuves, enfants = int(float(sys.argv[1])), int(sys.argv[2]), int(sys.argv[3])
    tiers = sys.argv[4] if len(sys.argv) == 5 else "rien"
    if tiers not in ("parents", "collateraux", "rien"):
        print("4e paramètre : parents | collateraux | rien"); sys.exit(1)

    print("=== Succession — Code de la famille SN (loi 72-61 du 12/06/1972) [TEXTE] ===")
    print(f"Masse successorale : {F(masse):>13} FCFA — {veuves} veuve(s), {enfants} enfant(s), tiers : {tiers}")
    reste = masse
    if veuves > 0:
        if enfants > 0:
            part_veuve_globale = masse * 0.25
            par_veuve = part_veuve_globale / veuves
            print(f"Veuve(s) : ¼ MAX (art. 530) = {F(part_veuve_globale)} FCFA" + (f" → {F(par_veuve)} par veuve (parts égales par tête, art. 529)" if veuves > 1 else ""))
            reste = masse - part_veuve_globale
        elif tiers in ("parents", "collateraux"):
            part_veuve_globale = masse * 0.5
            par_veuve = part_veuve_globale / veuves
            print(f"Veuve(s) : ½ (art. 531 — parents/collatéraux présents) = {F(part_veuve_globale)} FCFA" + (f" → {F(par_veuve)} par veuve (art. 529)" if veuves > 1 else ""))
            reste = masse - part_veuve_globale
        else:
            print(f"Veuve(s) : TOUT (art. 532 — seule héritière) = {F(masse)} FCFA")
            reste = 0
    if enfants > 0:
        par_enfant = reste / enfants
        print(f"Enfants : parts ÉGALES PAR TÊTE (art. 520) — {F(reste)} FCFA / {enfants} = {F(par_enfant)} FCFA chacun")
        print("  (aucune double part garçon/fille dans le code)")
    elif reste > 0 and tiers != "rien":
        print(f"Reste {F(reste)} FCFA → fente parents/collatéraux (art. 523 et s. — trancher article par article sur le texte)")
    print("--- LIMITES ---")
    print("[PRATIQUE] des partages coutumiers/religieux coexistent : le code n'est pas la seule réalité des familles.")
    print("Réserve héréditaire : 2/3 pour les descendants (art. 504) ; testament : olographe / acte public / mystique (art. 716).")
    print("Mutation par décès avant vente : jugement d'héridité obligatoire ; droits : pratique 1 % + fixe [PRATIQUE] vs CGI 2013 art. 472 3 %/10 % [NON TRANCHÉ].")

if __name__ == "__main__":
    main()
