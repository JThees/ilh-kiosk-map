"""Rebuild index.html from kiosks.csv + template.html.  Usage: python build_map.py
kiosks.csv columns: id,name,type,county,address,lat,lon   (type = Court | Library | Other)
New location? Add a row; get lat/lon from https://geocoding.geo.census.gov/geocoder/ (Find Locations
Using... > Address) or right-click the spot in Google Maps and copy the two numbers.
Kairos (AI Partner), with Jason. Dec 4 2026."""
import csv, json, pathlib
here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here / "kiosks.csv", encoding="utf-8")))
bad = [r for r in rows if r["type"] not in ("Court", "Library", "Other") or not r["lat"] or not r["lon"]]
if bad:
    raise SystemExit(f"fix these rows first (type must be Court/Library/Other, lat/lon filled): {[r['name'] for r in bad]}")
data = json.dumps([[r["name"], r["type"], r["county"], r["address"], float(r["lat"]), float(r["lon"])] for r in rows],
                  ensure_ascii=False, separators=(",", ":"))
(here / "index.html").write_text((here / "template.html").read_text(encoding="utf-8").replace("__DATA__", data), encoding="utf-8")
print(f"index.html rebuilt with {len(rows)} locations")
