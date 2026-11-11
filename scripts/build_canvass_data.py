"""Build the house + street dataset for the Nutley door-to-door tracker.

Sources (public, NJ Office of GIS / NJGIN, served from services2.arcgis.com):
  * Parcels_Composite_NJ_WM  - tax parcels; property class tells homes apart
  * Tran_road                - NG911 road centerlines (for drawing streets)
  * NJ_Municipal_Boundaries  - the township outline

Output: docs/canvass/nutley.json  (no owner names or values are kept)

Usage:
  python3 scripts/build_canvass_data.py            # download + build
  python3 scripts/build_canvass_data.py --raw DIR  # reuse/cache raw downloads in DIR
"""
import argparse
import json
import math
import os
import re
import urllib.parse
import urllib.request
from collections import defaultdict

BASE = "https://services2.arcgis.com/XVOqAjTOJ5P6ngMu/arcgis/rest/services"
PARCELS = BASE + "/Parcels_Composite_NJ_WM/FeatureServer/0/query"
ROADS = BASE + "/Tran_road/FeatureServer/0/query"
BOUNDARY = BASE + "/NJ_Municipal_Boundaries_3424/FeatureServer/0/query"
OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "canvass", "nutley.json")

# NJ MOD-IV property classes we treat as deliverable
#   2  = residential (1-4 family)    4C = apartments (5+ units)
#   4A = commercial (many on Franklin Ave have apartments upstairs) -> optional
CLASSES = {"2": "h", "4C": "a", "4A": "c"}

SUFFIX = {
    "AVENUE": "Ave", "AVE": "Ave", "AV": "Ave", "STREET": "St", "ST": "St",
    "PLACE": "Pl", "PL": "Pl", "ROAD": "Rd", "RD": "Rd", "DRIVE": "Dr", "DR": "Dr",
    "COURT": "Ct", "CT": "Ct", "LANE": "Ln", "LN": "Ln", "TERRACE": "Ter", "TER": "Ter",
    "TERR": "Ter", "PLAZA": "Plz", "PLZ": "Plz", "PARKWAY": "Pkwy", "PKWY": "Pkwy",
    "BOULEVARD": "Blvd", "BLVD": "Blvd", "WAY": "Way", "HIGHWAY": "Hwy", "HWY": "Hwy",
    "GARDENS": "Gdns", "CRESCENT": "Cres", "WALK": "Walk", "CIRCLE": "Cir", "CIR": "Cir",
}
# Spelling differences between the tax records and the road centerlines
ALIAS = {
    "Van Winkle Avenune": "Van Winkle Ave", "No Spring Garden Ave": "N Spring Garden Ave",
    "So Spring Garden Ave": "S Spring Garden Ave", "Msgr Blake Plz": "Monsignor Blake Plz",
    "Msgr Di Luca Plz": "Monsignor Deluca Plz", "Msgr Owens Pl": "Monsignor Owens Pl",
    "Saint Mary's Pl": "Saint Marys Pl", "Enclosure": "Enclosure St", "Oak Ridge Ave": "Oakridge Ave",
    "Meacham St": "Meacham Ave", "Sunset Drive East": "Sunset Dr", "Sunset Drive South": "Sunset Dr",
    "Sunset Drive West": "Sunset Dr", "Sunset Drive North": "Sunset Dr", "W Passaic Ave": "Passaic Ave",
}
DIRS = {"EAST": "E", "E": "E", "WEST": "W", "W": "W", "NORTH": "N", "N": "N", "SOUTH": "S", "S": "S"}


def fetch(url, params, cache=None):
    if cache and os.path.exists(cache):
        return json.load(open(cache))
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=data, headers={"User-Agent": "nutley-canvass-builder"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                d = json.load(r)
            if "error" in d:
                raise RuntimeError(d["error"])
            break
        except Exception:  # noqa: BLE001 - retry transient ArcGIS hiccups
            if attempt == 3:
                raise
    if cache:
        json.dump(d, open(cache, "w"))
    return d


def paged(url, params, raw, prefix):
    feats, off = [], 0
    while True:
        p = dict(params, resultOffset=off, resultRecordCount=2000, orderByFields="OBJECTID", f="json")
        cache = os.path.join(raw, f"{prefix}{off}.json") if raw else None
        d = fetch(url, p, cache)
        feats += d.get("features", [])
        if not d.get("exceededTransferLimit"):
            return feats
        off += 2000


def title(word):
    return word[:1] + word[1:].lower() if not re.match(r"^\d", word) else word.lower()


def norm_street(words):
    """Turn ['FRANKLIN', 'AVENUE'] into 'Franklin Ave'."""
    out = []
    for i, w in enumerate(words):
        w = w.strip(".,").upper()
        if not w:
            continue
        if i == 0 and w in DIRS and len(words) > 2:
            out.append(DIRS[w])
        elif i == len(words) - 1 and w in SUFFIX:
            out.append(SUFFIX[w])
        else:
            out.append(title(w))
    name = " ".join(out)
    return ALIAS.get(name, name)


NUM_RE = re.compile(r"^(\d+[A-Z]?(?:[-/&]\d+[A-Z]?)?|\d+\s*&\s*\d+)$")


def parse_loc(loc):
    """'29-31 UNION AVENUE C0102' -> ('29-31', 'Union Ave')."""
    loc = re.sub(r"\s+", " ", (loc or "").upper().replace(" & ", "&")).strip()
    toks = loc.split(" ")
    num = ""
    if toks and toks[0] == "REAR":
        toks = toks[1:]
    if toks and NUM_RE.match(toks[0]):
        num = toks.pop(0).replace("&", " & ")
    # street ends at the last suffix word; anything after is a unit code
    end = len(toks)
    for i, t in enumerate(toks):
        if t.strip(".,") in SUFFIX and i > 0:
            end = i + 1
    street = [t for t in toks[:end] if t not in ("REAR",)]
    return num, norm_street(street)


def ring_centroid(ring):
    a = cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        f = x1 * y2 - x2 * y1
        a += f
        cx += (x1 + x2) * f
        cy += (y1 + y2) * f
    if abs(a) < 1e-14:
        return sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring), 0
    return cx / (3 * a), cy / (3 * a), abs(a) / 2


def point_in(poly, x, y):
    inside = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


def num_key(n):
    m = re.match(r"\d+", n or "")
    return int(m.group()) if m else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", help="directory to cache raw downloads")
    args = ap.parse_args()
    if args.raw:
        os.makedirs(args.raw, exist_ok=True)

    parcels = paged(PARCELS, {
        "where": "MUN_NAME='NUTLEY TWP' AND PROP_CLASS IN ('2','4C','4A')",
        "outFields": "PAMS_PIN,PROP_CLASS,PROP_LOC,DWELL",
        "outSR": 4326, "geometryPrecision": 6, "returnGeometry": "true",
    }, args.raw, "p")
    bnd = fetch(BOUNDARY, {"where": "MUN='NUTLEY TWP'", "outFields": "MUN", "outSR": 4326,
                           "geometryPrecision": 6, "f": "json"},
                os.path.join(args.raw, "boundary.json") if args.raw else None)
    ring = max(bnd["features"][0]["geometry"]["rings"], key=len)
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    pad = 0.002
    roads = paged(ROADS, {
        "geometry": f"{min(xs)-pad},{min(ys)-pad},{max(xs)+pad},{max(ys)+pad}",
        "geometryType": "esriGeometryEnvelope", "inSR": 4326,
        "spatialRel": "esriSpatialRelIntersects", "where": "1=1",
        "outFields": "ST_PREDIR,ST_PRETYP,ST_NAME,ST_POSTYP,ST_POSDIR,ROADCLASS",
        "outSR": 4326, "geometryPrecision": 6,
    }, args.raw, "r")

    # --- houses: one per address (condo units at one address collapse into one stop)
    groups = {}
    for f in parcels:
        a, g = f["attributes"], f.get("geometry")
        if not g or not g.get("rings"):
            continue
        x, y, _ = max((ring_centroid(r) for r in g["rings"]), key=lambda c: c[2])
        num, street = parse_loc(a["PROP_LOC"])
        if not street:
            continue
        key = (num, street) if num else (a["PAMS_PIN"], street)
        cls = CLASSES[a["PROP_CLASS"]]
        e = groups.setdefault(key, {"num": num, "street": street, "pts": [], "units": 0, "cls": set()})
        e["pts"].append((x, y))
        e["units"] += max(1, a.get("DWELL") or 0) if cls != "c" else (a.get("DWELL") or 0)
        e["cls"].add(cls)

    streets = sorted({e["street"] for e in groups.values()})
    sidx = {s: i for i, s in enumerate(streets)}
    houses = []
    for e in groups.values():
        x = sum(p[0] for p in e["pts"]) / len(e["pts"])
        y = sum(p[1] for p in e["pts"]) / len(e["pts"])
        cls = "a" if "a" in e["cls"] else ("h" if "h" in e["cls"] else "c")
        if cls == "h" and len(e["pts"]) > 4:
            cls = "a"  # condo complex
        houses.append([sidx[e["street"]], e["num"], round(x, 6), round(y, 6), cls, e["units"]])
    houses.sort(key=lambda h: (h[0], num_key(h[1]), h[1]))

    # --- roads: polylines whose midpoint lies inside (or very near) Nutley
    road_out = []
    for f in roads:
        a, g = f["attributes"], f.get("geometry")
        if not g or not g.get("paths"):
            continue
        words = " ".join(w for w in [a.get("ST_PREDIR"), a.get("ST_PRETYP"), a.get("ST_NAME"),
                                     a.get("ST_POSTYP"), a.get("ST_POSDIR")] if w).split()
        name = norm_street(words) if words else ""
        for path in g["paths"]:
            mx, my = path[len(path) // 2]
            if not point_in(ring, mx, my):
                continue
            road_out.append([sidx.get(name, -1) if name else -1, name,
                             [[round(p[0], 6), round(p[1], 6)] for p in path],
                             (a.get("ROADCLASS") or "")[:2]])
    # Map unmatched road names (e.g. 'Kingsland St' vs parcels) by name; keep name for labels
    data = {
        "source": "NJ Office of GIS: Parcels Composite (MOD-IV), NG911 road centerlines, municipal boundaries",
        "streets": streets,
        "houses": houses,  # [streetIdx, number, lon, lat, class h/a/c, units]
        "roads": [[r[0], r[1], r[2], r[3]] for r in road_out],
        "boundary": [[round(p[0], 6), round(p[1], 6)] for p in ring],
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(data, fh, separators=(",", ":"))
    by = defaultdict(int)
    for h in houses:
        by[h[4]] += 1
    matched = sum(1 for r in road_out if r[0] >= 0)
    print(f"streets={len(streets)} houses={len(houses)} by_class={dict(by)} "
          f"roads={len(road_out)} roads_matched={matched} -> {os.path.relpath(OUT)} "
          f"({os.path.getsize(OUT)//1024} KB)")


if __name__ == "__main__":
    main()
