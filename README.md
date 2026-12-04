# Indiana Legal Help kiosk map

Live: **https://jthees.github.io/ilh-kiosk-map/**

A single page (`index.html`) showing every Indiana Legal Help kiosk: filter by type
(Courts / Libraries / Other) and county, search, "Closest to me", and Google Maps
directions for each location. Built on [Leaflet](https://leafletjs.com) with
OpenStreetMap tiles. Only public location details are published (name, type, county,
address); no contact information.

## Updating
1. Edit `kiosks.csv` (columns: id, name, type, county, address, lat, lon; type is Court, Library or Other).
   Coordinates for a new address: https://geocoding.geo.census.gov/geocoder/ or right-click the spot in Google Maps.
2. Run `python build_map.py` to regenerate `index.html` from `template.html`.
3. Commit and push. GitHub Pages republishes in about a minute.

*Kairos (AI Partner), with Jason Thees. December 2026.*
