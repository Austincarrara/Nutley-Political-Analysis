"""Pull the State's own sale and tax-list records for the 777 Bloomfield Avenue and Kingsland Street parcels.

Two public files from the New Jersey Division of Taxation
(https://www.nj.gov/treasury/taxation/lpt/statdata.shtml):

- the SR1A sales file: one row per recorded deed with a sale price, filed by the
  assessor from the SR-1A form that accompanies every deed (Sales2024.zip holds
  deeds recorded July 2023 to June 2024, and so on);
- the MOD-IV property assessment file: the municipal tax list for each year.

The public versions leave out owner and party names. This script keeps only the
Nutley (district 0716) rows for Block 2304, Lots 17 and 18 (777 and 789
Bloomfield Avenue, 413 Kingsland Street) and Block 2100, Lot 9, units C0001 and
C0002 (800 Bloomfield Avenue), and the four Kingsland Street redevelopment parcels
(Block 2000, Lots 1, 4 and 5, and Block 2101, Lot 1, the ON3 land covered by Ordinance 3589),
and 492 River Road (Block 1100, Lot 1), the data center already operating in Nutley,
and writes research/state-property-records.csv.

Owner mailing addresses are withheld except a corporate headquarters address
that identifies a company; city and state are kept.

usage: python3 -I scripts/state_property_records.py --work WORKDIR [--have DIR ...]
(the downloads, about 1.2 GB in all, go to WORKDIR and are deleted after use; --have names folders that
already hold the unzipped sales files, Sales2024.txt and so on, or the Nutley rows of a tax list saved as
nutley-2024.txt, and those are read instead of downloading again)
"""
import argparse
import csv
import io
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.nj.gov/treasury/taxation/"
SALES = {"Sales2023.zip": "2022-07 to 2023-06", "Sales2024.zip": "2023-07 to 2024-06",
         "Sales2025.zip": "2024-07 to 2025-06", "YTDSR1A2026.zip": "2025-07 to 2026-06"}
MODIV = ["2023", "2024", "2025", "2026"]
# addresses that identify a company rather than a person (shown in full)
CORPORATE = ("1 DNA WAY", "310 KINGSLAND ST", "340 KINGSLAND ST", "4 EMBARCADERO CENTER")

# SR1A extract layout (lpt/SR1Afilelayout.pdf), 1-based inclusive
SR1A = [("block", 351, 355), ("lot", 360, 364), ("lot_sfx", 365, 368), ("location", 298, 322),
        ("price", 38, 46), ("rtf", 88, 96), ("nu_code", 35, 37), ("deed_book", 329, 333),
        ("deed_page", 334, 338), ("deed_date", 339, 344), ("recorded", 345, 350), ("class", 627, 629),
        ("assessed", 74, 82), ("addl1_block", 370, 378), ("addl1_lot", 379, 387), ("addl1_qual", 388, 392),
        ("main_qual", 620, 624), ("grantor", 110, 144), ("grantee", 204, 238)]
# MOD-IV layout (lpt/modivlayout.pdf)
MOD = [("block", 5, 13), ("lot", 14, 22), ("qual", 23, 33), ("class", 56, 58), ("location", 59, 83),
       ("owner_street", 211, 235), ("owner_city", 236, 260), ("deed_book", 296, 300), ("deed_page", 301, 305),
       ("deed_date", 307, 312), ("price", 313, 321), ("epl_own", 360, 361), ("epl_use", 362, 363),
       ("epl_desc", 364, 366), ("statute", 379, 390), ("facility", 391, 410), ("land", 421, 429),
       ("improvement", 430, 438), ("net", 439, 447), ("old_id", 522, 550), ("acres", 119, 127),
       ("zoning", 168, 171), ("last_tax", 601, 609)]


def cut(line, spec):
    return {k: line[a - 1:b].strip() for k, a, b in spec}


def wanted(block, lot, qual=""):
    b, l = block.lstrip("0"), lot.lstrip("0")
    if b == "2304" and l.split(".")[0] in ("17", "18"):
        return True
    if (b == "2000" and l in ("1", "4", "5")) or (b == "2101" and l == "1"):
        return True
    if b == "1100" and l == "1":  # 492 River Road, the data center already in Nutley
        return True
    return b == "2100" and l == "9" and qual.strip() in ("C0001", "C0002")


def ymd(s):
    s = s.strip()
    if len(s) != 6 or not s.isdigit():
        return ""
    yy, mm, dd = int(s[0:2]), s[2:4], s[4:6]
    return f"{2000 + yy if yy < 70 else 1900 + yy}-{mm}-{dd}"


def mdy(s):
    s = s.strip()
    return f"{2000 + int(s[4:6])}-{s[0:2]}-{s[2:4]}" if len(s) == 6 and s.isdigit() and s != "000000" else ""


def money(s, cents=False):
    s = s.strip()
    if not s or not s.replace(".", "").isdigit():
        return ""
    v = float(s) if "." in s else (int(s) / 100 if cents else int(s))
    return f"{v:.2f}"


def acres(s):
    """MOD-IV acreage carries four implied decimals."""
    s = s.strip()
    return f"{int(s) / 10000:.4f}" if s.isdigit() and int(s) else ""


def signed_cents(s):
    """A MOD-IV tax amount in cents, whose last character may carry the sign as an overpunch."""
    s = s.strip()
    if not s:
        return ""
    pos, neg = "{ABCDEFGHI", "}JKLMNOPQR"
    last, sign = s[-1], 1
    if last in pos:
        last = str(pos.index(last))
    elif last in neg:
        last, sign = str(neg.index(last)), -1
    digits = s[:-1] + last
    if not digits.isdigit():
        return ""
    return f"{sign * int(digits) / 100:.2f}"


def fetch(url, dest):
    subprocess.run(["curl", "-sS", "-L", "--fail", "--max-time", "900", "-o", dest, url], check=True)


def lines_of(zpath, member_filter=None):
    # the State's assessment archives use Deflate64, which Python's zipfile cannot read, so stream through unzip
    names = subprocess.run(["unzip", "-Z1", zpath], capture_output=True, text=True, check=True).stdout.splitlines()
    for name in names:
        if name.endswith("/") or (member_filter and not member_filter(name)):
            continue
        proc = subprocess.Popen(["unzip", "-p", zpath, name], stdout=subprocess.PIPE)
        for raw in io.TextIOWrapper(proc.stdout, encoding="latin-1"):
            if raw.startswith("0716"):
                yield name, raw.rstrip("\r\n")
        proc.wait()


def saved(have, name):
    for d in have:
        if os.path.exists(os.path.join(d, name)):
            return os.path.join(d, name)
    return None


def text_lines(path):
    with open(path, encoding="latin-1") as fh:
        for raw in fh:
            if raw.startswith("0716"):
                yield path, raw.rstrip("\r\n")


def source(url, zname, have_name, work, have, member_filter=None):
    """Lines of the Nutley district from a saved copy if there is one, otherwise from a fresh download."""
    local = saved(have, have_name)
    if local:
        yield from text_lines(local)
        return
    dest = os.path.join(work, zname)
    fetch(url, dest)
    try:
        yield from lines_of(dest, member_filter)
    finally:
        os.remove(dest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--have", nargs="*", default=[])
    args = ap.parse_args()
    os.makedirs(args.work, exist_ok=True)
    out = []
    for fname, period in SALES.items():
        url = BASE + "lpt/statdata/" + fname
        for _, line in source(url, fname, fname.replace(".zip", ".txt"), args.work, args.have):
            r = cut(line, SR1A)
            if not wanted(r["block"], r["lot"] + ("." + r["lot_sfx"] if r["lot_sfx"] else ""), r["main_qual"]):
                continue
            lot = r["lot"].lstrip("0") + ("." + r["lot_sfx"] if r["lot_sfx"] else "")
            out.append(dict(record="deed sale (SR1A)", source_url=url, period=period, tax_year="",
                            block=r["block"].lstrip("0"), lot=lot, qual=r["main_qual"],
                            also=(r["addl1_block"].lstrip("0") + "/" + r["addl1_lot"].lstrip("0") + " " + r["addl1_qual"]).strip(" /"),
                            location=r["location"], prop_class=r["class"], deed_book=r["deed_book"], deed_page=r["deed_page"].lstrip("0"),
                            deed_date=ymd(r["deed_date"]), recorded=ymd(r["recorded"]), price=money(r["price"]),
                            transfer_fee=money(r["rtf"], cents=True), nu_code=r["nu_code"], land="", improvement="", net=money(r["assessed"]),
                            owner_mail="", exempt="", acres="", zoning="", last_year_tax="",
                            names_in_file="no" if not (r["grantor"] or r["grantee"]) else "yes"))
    for year in MODIV:
        url = BASE + f"pdf/lpt/modiv-{year}.zip"
        for _, line in source(url, f"modiv-{year}.zip", f"nutley-{year}.txt", args.work, args.have, lambda n: "essex" in n.lower()):
            r = cut(line, MOD)
            # a split lot is written "18  01" in this file
            parts = r["lot"].split()
            r["lot"] = parts[0].lstrip("0") + ("." + parts[1] if len(parts) > 1 else "") if parts else ""
            if not wanted(r["block"], r["lot"], r["qual"]):
                continue
            street = r["owner_street"]
            shown = street if street.upper().startswith(CORPORATE) else ("[street withheld]" if street else "")
            exempt = " ".join(x for x in (r["statute"], r["facility"]) if x)
            out.append(dict(record="tax list (MOD-IV)", source_url=url, period="", tax_year=year,
                            block=r["block"].lstrip("0"), lot=r["lot"].lstrip("0"), qual=r["qual"], also=r["old_id"],
                            location=r["location"], prop_class=r["class"], deed_book=r["deed_book"], deed_page=r["deed_page"].lstrip("0"),
                            deed_date=mdy(r["deed_date"]), recorded="", price=money(r["price"]), transfer_fee="", nu_code="",
                            land=money(r["land"]), improvement=money(r["improvement"]), net=money(r["net"]),
                            owner_mail=(shown + ", " + r["owner_city"]).strip(", "), exempt=exempt,
                            acres=acres(r["acres"]), zoning=r["zoning"], last_year_tax=signed_cents(r["last_tax"]), names_in_file="no"))
    out.sort(key=lambda d: (d["record"], d["tax_year"] or d["recorded"], d["block"], d["lot"], d["qual"]))
    path = os.path.join(ROOT, "research", "state-property-records.csv")
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    print(f"wrote {path} ({len(out)} rows)")


if __name__ == "__main__":
    sys.exit(main())
