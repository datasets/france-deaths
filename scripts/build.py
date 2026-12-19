"""Build monthly deaths in France since 1946 from INSEE's civil-registration series (état civil),
https://www.insee.fr/fr/statistiques/fichier/9053719/T79MDEC.csv (kept in archive/; the address changes each release).
Metropolitan France from 1946; whole France (with the overseas departments) monthly from 1994 and yearly from 1957.
Deaths at all ages and of infants under one year. Writes data/deaths-monthly.csv and data/deaths-annual.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLS = {("FM", "DEC"): "deaths_metropolitan", ("FR", "DEC"): "deaths_france",
        ("FM", "DEC1A"): "infant_deaths_metropolitan", ("FR", "DEC1A"): "infant_deaths_france"}


def main():
    vals, annual = {}, {}
    with open(ROOT / "archive" / "T79MDEC.csv", newline="", encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter=";"):
            col = COLS[(r["CHAMP2"], r["EVENEMENT"])]
            n = r["NBDEC"].strip()
            if n == "nd":  # not available: whole France before 1994
                continue
            assert n.isdigit(), r
            if r["MDEC"] == "AN":
                annual[(r["ANNEE_1946_2025"], col)] = int(n)
            else:
                vals.setdefault((r["ANNEE_1946_2025"], r["MDEC"]), {})[col] = int(n)
    for (year, col), total in annual.items():
        months = [v[col] for (y, _), v in vals.items() if y == year and col in v]
        if len(months) == 12:
            assert sum(months) == total, (year, col)
    keys = sorted(vals)
    assert keys[0] == ("1946", "01") and len(keys) >= 960, (keys[0], len(keys))
    with open(ROOT / "data" / "deaths-monthly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month"] + list(COLS.values()))
        for y, m in keys:
            w.writerow([f"{y}-{m}"] + [vals[(y, m)].get(c, "") for c in COLS.values()])
    years = sorted({y for y, _ in annual})
    with open(ROOT / "data" / "deaths-annual.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year"] + list(COLS.values()))
        for y in years:
            w.writerow([y] + [annual.get((y, c), "") for c in COLS.values()])
    print(f"{len(keys)} months, {keys[0]} to {keys[-1]}; monthly sums match annual totals")


if __name__ == "__main__":
    main()
