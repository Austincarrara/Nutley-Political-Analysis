"""For large suppliers with no matched new-award item, find where the Board's own records mention them.

usage: vendor_mentions.py --work WORKDIR [--min 100000]   -> research/vendor-mentions.csv

For each such payee, searches agendas, resolution bundles, minutes and ordinances (not bill lists) for the payee's name and reports how many
documents of each kind mention it, the first and last dates, and one sample passage. It also counts the Clerk's published notices
(research/award-notices.csv, fetched into the extra cache by award_notices.py --fetch) that name the payee. A payee with resolutions behind it is "explained";
one with no mention outside bill lists is a question to put to the Clerk. Name matching is by the leading words of the bill-list name, so a
miss can also mean the Board's documents spell the name differently.
"""
import argparse, collections, csv, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..", "research")
SKIP = {"777NUTLEY", "AMAZON COM SERVICES", "STAPLES", "W B MASON", "NJ DEP GREEN ACRES PRES TRUST", "NUTLEY JR RAIDER BOOSTER CLUB"}


def pattern_for(payee):
    t = [x for x in re.sub(r"[^A-Za-z0-9&' ]", " ", payee).split() if x.upper() not in {"INC", "LLC", "CO", "CORP", "THE"}]
    t = [("&" if x == "&" else x) for x in t]
    lead = t[:2] if len(t) >= 2 else t
    if len(lead) == 2 and (len(lead[0]) == 1 or len(lead[1]) == 1):
        lead = t[:3]
    return r"[\s\.,]*".join(re.escape(x) for x in lead)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--work", required=True); ap.add_argument("--min", type=float, default=100000)
    a = ap.parse_args()
    summ = list(csv.DictReader(open(os.path.join(R, "vendor-summary.csv"), encoding="utf-8")))
    targets = [r for r in summ if r["nature"] == "contracted supplier" and not r["award_mix_new_awards"] and float(r["total"]) >= a.min and r["payee"] not in SKIP]
    out = []
    for r in targets:
        pat = pattern_for(r["payee"])
        cmd = [sys.executable, "-I", os.path.join(HERE, "cache_tool.py"), "--work", a.work, "grep", pat, "--scope", "meetings", "-n", "400", "-w", "160", "-i"]
        txt = subprocess.run(cmd, capture_output=True, text=True).stdout
        docs = {}
        for blk in txt.split("\n## ")[1:]:
            head = blk.split("\n")[0]
            m = re.match(r"(.*?) · (\d{4}-\d{2}-\d{2}) · (.*?) \| p(\d+)", head)
            if not m:
                continue
            body, date, label = m.group(1), m.group(2), m.group(3)
            lab = label.lower()
            if "bill list" in lab:
                continue
            kind = "resolution" if "resolution" in lab else "agenda" if "agenda" in lab else "minutes" if "minute" in lab else "ordinance" if "ord" in lab else "other"
            snip = re.sub(r"\s+", " ", " ".join(blk.split("\n")[1:]))
            key = (date, label)
            if key not in docs:
                docs[key] = (kind, body, snip)
        ncmd = [sys.executable, "-I", os.path.join(HERE, "cache_tool.py"), "--work", a.work, "grep", pat, "--scope", "extra", "--url",
                r"nutleynj\.org/media/Public(%20| )Notices", "-n", "100", "-w", "120", "-i"]
        ntxt = subprocess.run(ncmd, capture_output=True, text=True).stdout
        notices = sorted({blk.split(" | ")[0].strip() for blk in ntxt.split("\n## ")[1:]} | ({ntxt.split("\n")[0][3:].split(" | ")[0].strip()} if ntxt.startswith("## ") else set()))
        by = collections.Counter(v[0] for v in docs.values())
        dates = sorted(k[0] for k in docs)
        sample = ""
        for pref in ("resolution", "agenda", "minutes", "ordinance", "other"):
            for k, v in sorted(docs.items()):
                if v[0] == pref:
                    sample = f"{k[0]} {k[1]}: {v[2][:230]}"; break
            if sample:
                break
        out.append({"payee": r["payee"], "paid_total": r["total"], "paid_first": r["first"], "paid_last": r["last"], "top_department": r["top_department"],
                    "docs_resolution": by["resolution"], "docs_agenda": by["agenda"], "docs_minutes": by["minutes"], "docs_ordinance": by["ordinance"],
                    "docs_clerk_notice": len(notices), "first_mention": dates[0] if dates else "", "last_mention": dates[-1] if dates else "", "sample": sample,
                    "reading": "named in Board resolutions or agendas" if (by["resolution"] or by["agenda"]) else ("named only in minutes" if by["minutes"] else ("named only in the Clerk's published notices" if notices else "not named in any Board document or Clerk's notice searched"))})
        print(f"{r['payee'][:34]:34} res {by['resolution']:3} agenda {by['agenda']:3} min {by['minutes']:3}", flush=True)
    cols = list(out[0].keys())
    with open(os.path.join(R, "vendor-mentions.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)


if __name__ == "__main__":
    main()
