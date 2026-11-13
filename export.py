"""Export tonprenom JSON (built from INSEE fichier des prénoms 2025) to CSV.
Usage: python3 export.py [/opt/pierref/tonprenom/site/data]  -> data/*.csv"""
import csv
import json
import sys
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "/opt/pierref/tonprenom/site/data")
Y0, Y1 = 1900, 2025
out = Path(__file__).parent / "data"
out.mkdir(exist_ok=True)

index = json.loads((SRC / "index.json").read_text())
with open(out / "prenoms_totaux.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["prenom", "naissances_depuis_1900", "part_garcons"])
    w.writerows(index)

years = list(range(Y0, Y1 + 1))
rows = 0
with open(out / "prenoms_par_annee.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["prenom", "sexe", *years])
    for path in sorted((SRC / "n").glob("*.json")):
        d = json.loads(path.read_text())
        for sexe, key in (("M", "m"), ("F", "f")):
            serie = d.get(key) or []
            assert len(serie) in (0, len(years)), (path, key, len(serie))
            if sum(serie) >= 100:  # names with at least 100 births for that sex; INSEE hides rare names anyway
                w.writerow([d["n"], sexe, *serie]); rows += 1
print("totaux:", len(index), "par annee:", rows)
