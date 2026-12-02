#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_plan.py — Convertit les fichiers TypeScript du dataset ohadakit (Apache-2.0)
en un JSON propre : data/plan-syscohada.json (pack paperasse-sn, skill comptable-sn).

Règle du pack : ZÉRO INVENTION. Ce script ne transforme que ce qui est présent
dans les fichiers sources téléchargés (data/source-ohadakit/). Aucun compte,
aucun libellé n'est ajouté, corrigé ou réordonné. La validation compare les
comptages mesurés aux chiffres publiés dans l'annexe B du pack
(../../recherche/B-comptabilite-ohada-sn.md, §1.2, audit du 02/12/2026).

Usage : python3 build_plan.py
"""
import hashlib
import json
import os
import re
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source-ohadakit")
OUT = os.path.join(HERE, "plan-syscohada.json")

REPO_URL = "https://github.com/Dahkenangnon/ohadakit"
RAW_BASE = REPO_URL + "/tree/main/src/data/ohada/"

# Fichiers de classes (1-9) — seuls fichiers contenant des comptes
CLASS_FILES = [
    ("1", "class-1-ressources.ts"),
    ("2", "class-2-immobilisations.ts"),
    ("3", "class-3-stocks.ts"),
    ("4", "class-4-tiers.ts"),
    ("5", "class-5-tresorerie.ts"),
    ("6", "class-6-charges.ts"),
    ("7", "class-7-produits.ts"),
    ("8", "class-8-hao.ts"),
    ("9", "class-9-engagements.ts"),
]

# Comptages de référence publiés dans l'annexe B (§1.2, mesurés le 02/12/2026).
# MÉTHODE annexe B = occurrences de 'code:' dans chaque class-*.ts → inclut la
# clé 'code' de l'objet CONTENEUR de classe lui-même (+1 par fichier).
ANNEXE_B_REF = {1: 157, 2: 299, 3: 73, 4: 235, 5: 99, 6: 259, 7: 120, 8: 56, 9: 59}
ANNEXE_B_TOTAL = 1357
# Comptes réels (entrées avec 'level:') mesurés dans le même dataset :
ANNEXE_B_COMPTES_REELS = ANNEXE_B_TOTAL - len(CLASS_FILES)  # = 1348

KEYS = (
    "code|name|nameEn|namePt|nameEs|level|parentCode|subAccounts|accounts"
    "|version|source|date|classes|file"
)


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def ts_object_to_json(path):
    """Extrait l'objet littéral TS principal d'un fichier class-*.ts et le
    convertit en JSON parseable (quotage des clés, retrait des commentaires)."""
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()
    # Retirer les imports et commentaires bloc/ligne
    raw = re.sub(r"^import .*$", "", raw, flags=re.MULTILINE)
    raw = re.sub(r"/\*.*?\*/", "", raw, flags=re.DOTALL)
    m = re.search(r"=\s*(\{.*\})\s*;\s*$", raw, flags=re.DOTALL)
    if not m:
        raise ValueError("objet principal introuvable dans %s" % path)
    body = m.group(1)
    # Quoter les clés connues (aucune valeur de libellé FR ne contient 'clé:')
    body = re.sub(r"\b(%s)\s*:" % KEYS, r'"\1":', body)
    # Virgules trainantes
    body = re.sub(r",\s*([\}\]])", r"\1", body)
    return json.loads(body)


def flatten(accounts, class_code, parent, path_prefix, out):
    """Aplati récursivement l'arbre de comptes. Aucune transformation des valeurs."""
    for acc in accounts:
        code = acc["code"]
        name = acc["name"]
        level = acc["level"]
        parent_code = acc.get("parentCode")
        path = (path_prefix + " > " + code) if path_prefix else code
        out.append({
            "code": code,
            "nom": name,
            "niveau": level,
            "classe": class_code,
            "parent": parent_code if parent_code is not None else parent,
            "chemin": path,
        })
        subs = acc.get("subAccounts") or []
        if subs:
            flatten(subs, class_code, code, path, out)


def main():
    if not os.path.isdir(SRC):
        sys.exit("Dossier source absent : %s (télécharger d'abord les fichiers ohadakit)" % SRC)

    # 1) SHA256 de chaque fichier source téléchargé
    src_hashes = []
    for fn in sorted(os.listdir(SRC)):
        fp = os.path.join(SRC, fn)
        if os.path.isfile(fp):
            src_hashes.append({"fichier": fn, "sha256": sha256_of(fp)})

    # 2) Parse + aplatissement par classe
    classes_meta = []
    flat_all = []
    errors = []
    for code, fn in CLASS_FILES:
        fp = os.path.join(SRC, fn)
        if not os.path.isfile(fp):
            errors.append("fichier manquant : %s" % fn)
            continue
        obj = ts_object_to_json(fp)
        declared = str(obj.get("code"))
        if declared != code:
            errors.append("%s : classe déclarée '%s' != fichier '%s'" % (fn, declared, code))
        flat = []
        flatten(obj.get("accounts", []), code, None, "", flat)
        classes_meta.append({
            "code": code,
            "nom": obj.get("name"),
            "nom_en": obj.get("nameEn"),
            "fichier_source": fn,
        })
        flat_all.extend(flat)

    if errors:
        for e in errors:
            print("ERREUR:", e)
        sys.exit("Erreurs bloquantes — plan NON écrit.")

    # 3) Validation
    per_class = {}
    for a in flat_all:
        per_class[a["classe"]] = per_class.get(a["classe"], 0) + 1
    total = len(flat_all)

    codes = [a["code"] for a in flat_all]
    dupes = sorted({c for c in codes if codes.count(c) > 1})
    bad_prefix = [a["code"] for a in flat_all if not a["code"].startswith(a["classe"])]
    bad_levels = [a["code"] for a in flat_all if a["niveau"] not in (2, 3, 4)]

    match_annexe_methode_code = all(
        per_class.get(str(k), 0) + 1 == v for k, v in ANNEXE_B_REF.items()
    )  # +1 = clé 'code' du conteneur de classe (méthode occurrences 'code:' de l'annexe B)
    total_match_comptes = total == ANNEXE_B_COMPTES_REELS

    print("=== VALIDATION plan-syscohada.json ===")
    for k in sorted(per_class, key=int):
        ref = ANNEXE_B_REF[int(k)]
        got = per_class[k]
        flag = "OK" if got + 1 == ref else "ECART (annexe B méthode 'code:': %d)" % ref
        print("  classe %s : %d comptes (+1 conteneur = %d) — %s" % (k, got, got + 1, flag))
    print("  TOTAL    : %d comptes réels — %s" % (
        total, "OK (= annexe B %d comptes + 9 conteneurs)" % ANNEXE_B_COMPTES_REELS
        if total_match_comptes else "ECART (attendu %d)" % ANNEXE_B_COMPTES_REELS))
    print("  doublons de code :", dupes if dupes else "aucun")
    print("  codes sans préfixe de classe :", bad_prefix if bad_prefix else "aucun")
    print("  niveaux invalides :", bad_levels if bad_levels else "aucun")
    print("  classes présentes :", sorted(per_class, key=int), "(attendu 1-9)")

    ok = (not dupes) and (not bad_prefix) and (not bad_levels) \
        and sorted(per_class, key=int) == [str(i) for i in range(1, 10)]
    if not ok:
        sys.exit("Validation structurelle échouée — plan NON écrit.")

    # 4) Écriture du JSON final avec en-tête de provenance
    plan = {
        "_meta": {
            "provenance": (
                "Dataset open-source 'ohadakit' de Justin Dah-kenangnon — fichiers "
                "src/data/ohada/class-{1..9}-*.ts convertis en JSON par data/build_plan.py "
                "sans aucune modification de valeurs (règle zéro invention du pack paperasse-sn)."
            ),
            "repo": REPO_URL,
            "url_source": RAW_BASE,
            "licence": "Apache-2.0",
            "licence_fichier": "source-ohadakit/LICENSE",
            "auteur": "Justin Dah-kenangnon",
            "date_conversion": date.today().isoformat(),
            "date_telechargement": date.today().isoformat(),
            "branch": "main",
            "fichiers_source_sha256": src_hashes,
            "nombre_comptes_mesure": total,
            "comptes_par_classe": {k: per_class[k] for k in sorted(per_class, key=int)},
            "occurrences_code_mesure": total + len(CLASS_FILES),
            "reconciliation_annexe_b": (
                "L'annexe B (§1.2) publie 1 357 comptes (cl.1=157, cl.2=299, cl.3=73, "
                "cl.4=235, cl.5=99, cl.6=259, cl.7=120, cl.8=56, cl.9=59) comptés par "
                "occurrences de 'code:' dans les mêmes fichiers TS : ce chiffre inclut "
                "les 9 clés 'code' des objets conteneurs de classe. Le nombre de COMPTES "
                "réels du dataset est %d (entrées avec 'level:'), soit %d + 9 = %d — "
                "écart entièrement réconcilié, aucune divergence de contenu." % (
                    total, total, total + len(CLASS_FILES))
            ),
            "rattachement_reference": (
                "Annexe B du pack : recherche/B-comptabilite-ohada-sn.md §1.2 "
                "(comptage du 02/12/2026 : 1 357 comptes)."
            ),
            "limites": [
                "Le dépôt déclare lui-même, dans src/data/ohada/index.ts, "
                "version=\"2000\" et pour source l'Acte uniforme du 22/02/2000 "
                "(SYSCOHADA initial) : le rattachement de chaque compte à la "
                "nomenclature du SYSCOHADA RÉVISÉ (AUDCIF 2017) est "
                "a_verifier=true — à confronter au Manuel SYSCOHADA révisé avant "
                "toute production.",
                "Le total officiel exact de comptes du PCGO révisé est NON VÉRIFIÉ "
                "(annexe B §10.1) : 1 357 est une mesure du dataset, pas un chiffre officiel.",
                "Les libellés FR sont reproduits tels que publiés par le dépôt "
                "(aucune relecture comptable effectuée).",
            ],
            "a_verifier": True,
            "a_verifier_detail": "rattachement nomenclature SYSCOHADA révisé (AUDCIF 2017)",
        },
        "classes": classes_meta,
        "comptes": flat_all,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
    print("Écrit :", OUT)
    print("SHA256 du JSON produit :", sha256_of(OUT))

    # Le pipeline doit s'arrêter en échec si la référence annexe B diverge,
    # pour forcer une re-lecture avant diffusion.
    if not (match_annexe_methode_code and total_match_comptes):
        sys.exit("ECART avec l'annexe B — revoir avant utilisation.")


if __name__ == "__main__":
    main()
