#!/usr/bin/env python3
"""Build the verified diabetes prevalence snapshot for "Diabetes Across the World".

Inputs (frozen copies of the official responses retrieved December 25, 2026):
  research/diabetes-across-the-world/data/worldbank-SH.STA.DIAB.ZS-2024-api.json
  research/diabetes-across-the-world/data/worldbank-countries-api.json
  research/diabetes-across-the-world/data/worldbank-indicator-SH.STA.DIAB.ZS-api.json
Output:
  research/diabetes-across-the-world/data/diabetes-prevalence-2024.json

Rules: regional/income aggregates (World Bank region "Aggregates") are excluded from the
country list; unavailable values stay null (never 0); values are kept exactly as published.
Usage: python3 scripts/build_diabetes_snapshot.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "research/diabetes-across-the-world/data"

DISPLAY = {
    "USA": "United States (USA)", "TUR": "Türkiye", "EGY": "Egypt", "IRN": "Iran",
    "RUS": "Russia", "KOR": "South Korea", "PRK": "North Korea", "COD": "DR Congo",
    "COG": "Congo", "KGZ": "Kyrgyzstan", "SVK": "Slovakia", "LAO": "Laos", "VNM": "Vietnam",
    "BRN": "Brunei", "SYR": "Syria", "VEN": "Venezuela", "BOL": "Bolivia", "TZA": "Tanzania",
    "MDA": "Moldova", "FSM": "Micronesia", "BHS": "Bahamas", "GMB": "Gambia", "YEM": "Yemen",
    "HKG": "Hong Kong SAR, China", "MAC": "Macao SAR, China", "PRI": "Puerto Rico",
    "VIR": "U.S. Virgin Islands", "VGB": "British Virgin Islands", "NRU": "Nauru",
    "CIV": "Côte d'Ivoire", "STP": "São Tomé and Príncipe", "PSE": "Palestine",
}

def main():
    api = json.loads((D / "worldbank-SH.STA.DIAB.ZS-2024-api.json").read_text())
    countries = json.loads((D / "worldbank-countries-api.json").read_text())
    indicator = json.loads((D / "worldbank-indicator-SH.STA.DIAB.ZS-api.json").read_text())
    meta = {c["id"]: c for c in countries[1]}
    rows, aggregates, unclassified = [], [], []
    for r in api[1]:
        if r["indicator"]["id"] != "SH.STA.DIAB.ZS" or r["date"] != "2024":
            raise SystemExit(f"unexpected row {r}")
        iso = r["countryiso3code"]
        m = meta.get(iso)
        if not iso or m is None:
            unclassified.append(r["country"]["value"]); continue
        if m["region"]["value"] == "Aggregates" or m["region"]["id"] == "NA" and m["region"]["value"] == "Aggregates":
            aggregates.append(iso); continue
        v = r["value"]
        if v == 0:
            raise SystemExit(f"zero value for {iso}; review before publishing")
        rows.append({
            "iso3": iso,
            "iso2": m["iso2Code"],
            "name": DISPLAY.get(iso, r["country"]["value"]),
            "world_bank_name": r["country"]["value"],
            "value": v,
            "year": 2024,
            "status": "available" if v is not None else "missing",
        })
    rows.sort(key=lambda x: x["iso3"])
    avail = [x for x in rows if x["value"] is not None]
    ranked = sorted(avail, key=lambda x: (-x["value"], x["name"]))
    rank = 0; prev = None
    for i, x in enumerate(ranked, 1):
        if x["value"] != prev:
            rank = i; prev = x["value"]
        x["rank"] = rank
    ind = indicator[1][0]
    out = {
        "title": "Diabetes prevalence, age-standardized, adults aged 20-79, 2024",
        "indicator": {"id": ind["id"], "name": ind["name"], "definition": ind["sourceNote"],
                      "source_organization": ind["sourceOrganization"], "database": ind["source"]["value"]},
        "original_provider": "International Diabetes Federation, IDF Diabetes Atlas, 11th edition (2025)",
        "reference_year": 2024,
        "age_range": "Adults aged 20-79 years",
        "age_standardization": "Age-standardized (IDF: age-adjusted comparative prevalence), standardized to the age structure of the world population",
        "retrieved": "2026-12-25",
        "world_bank_last_updated": api[0].get("lastupdated"),
        "sources": {
            "world_bank_api": "https://api.worldbank.org/v2/country/all/indicator/SH.STA.DIAB.ZS?format=json&date=2024&per_page=400",
            "world_bank_indicator": "https://data.worldbank.org/indicator/SH.STA.DIAB.ZS",
            "idf_diabetes_atlas": "https://diabetesatlas.org/",
        },
        "missing_data_treatment": "Countries and economies without a published 2024 value are stored as null and shown as 'No data available' (gray on the map). They are never shown as zero and are not ranked.",
        "counts": {
            "countries_and_economies": len(rows),
            "with_value": len(avail),
            "missing": len(rows) - len(avail),
            "aggregates_excluded": len(aggregates) + len(unclassified),
        },
        "aggregates_excluded": sorted(aggregates) + sorted(unclassified),
        "countries": rows,
    }
    (D / "diabetes-prevalence-2024.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out["counts"]), "aggregates:", len(aggregates), "unclassified:", unclassified)

if __name__ == "__main__":
    main()
