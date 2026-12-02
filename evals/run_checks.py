#!/usr/bin/env python3
"""run_checks.py — runner d'évals déterministes du pack paperasse-sn.

Parcourt skills/*/evals/evals.json, exécute chaque scénario ayant un champ "script",
et vérifie que les chiffres de expected_output apparaissent dans la sortie réelle.
Les scénarios sans script (questions pièges LLM) sont listés comme "LLM" (à runner
avec votre infrastructure de juge).
Sortie : tableau PASS/FAIL par scénario. Exit code 1 si au moins un FAIL.
Usage : python3 evals/run_checks.py [chemin_du_pack]
"""
import json, re, subprocess, sys
from pathlib import Path

def nums(s: str) -> list[str]:
    """Extrait les nombres au format FR (1 234 567 ou 2345) d'une chaîne."""
    return re.findall(r"\d[\d\s\u202f.,]*\d|\d", s.replace("\u202f", " "))

def normalize(o: str) -> str:
    return re.sub(r"\s+", "", o).replace(",", "").replace("\u202f", "")

def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
    total = passed = failed = llm = 0
    print(f"=== Évals paperasse-sn ({root}) ===")
    for evf in sorted(root.glob("skills/*/evals/evals.json")):
        skill = evf.parent.parent.name
        raw = json.loads(evf.read_text(encoding="utf-8"))
        evals = raw["evals"] if isinstance(raw, dict) else raw
        for e in evals:
            total += 1
            if not e.get("script"):
                llm += 1
                print(f"  [{skill}] {e['id']:<32} LLM  (à runner : prompt + assertions)")
                continue
            cmd = [sys.executable] + e["script"].split() 
            r = subprocess.run(cmd, cwd=evf.parent.parent, capture_output=True, text=True, timeout=30)
            if r.returncode != 0:
                failed += 1
                print(f"  [{skill}] {e['id']:<32} FAIL (script exit {r.returncode})")
                print("    stderr:", r.stderr.strip()[:200])
                continue
            out = normalize(r.stdout)
            attendus = [n for n in nums(e.get("expected_output", "")) if len(n) >= 2]
            manquants = [n for n in attendus if normalize(n) not in out]
            if manquants:
                failed += 1
                print(f"  [{skill}] {e['id']:<32} FAIL — chiffres attendus absents : {manquants}")
            else:
                passed += 1
                print(f"  [{skill}] {e['id']:<32} PASS ({len(attendus)} chiffres vérifiés)")
    print(f"=== Résumé : {passed} PASS / {failed} FAIL / {llm} LLM à runner ===")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
