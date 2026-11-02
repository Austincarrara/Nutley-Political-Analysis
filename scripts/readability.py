"""Rough reading-level check for the resident-facing wording.

usage: python3 -I scripts/readability.py [site/data/site-data.json]

Prints the Flesch-Kincaid grade level and Flesch reading ease for each block of plain-language text in the data bundle: the start-here
panel, the card headlines and why-it-matters lines, the glossary, the what-you-can-do steps, the family section (including the chart check) and the One Nutley section. The syllable count is
a vowel-group heuristic, so scores are approximate (within about a grade). Numbers, dollar amounts and dates are removed first because
they inflate the grade without making a sentence harder to follow. Exits 1 if any block averages above grade 11.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    n = len(re.findall(r"[aeiouy]{1,2}", w))
    return max(1, n)


def clean(t):
    t = re.sub(r"\$[\d,.]+(?:\s?(?:million|billion))?", "an amount", t)
    t = re.sub(r"\b\d[\d,.:%]*\b", "n", t)
    t = re.sub(r"\b(?:Res|Ord|No)\.\s?", "", t)
    return t


def stats(texts):
    words = sents = syl = 0
    for t in texts:
        t = clean(t)
        for s in re.split(r"(?<=[.!?])\s+|\n+", t):
            ws = re.findall(r"[A-Za-z’'-]+", s)
            if len(ws) < 3:
                continue
            sents += 1
            words += len(ws)
            syl += sum(syllables(w) for w in ws)
    if not sents or not words:
        return None
    fk = 0.39 * words / sents + 11.8 * syl / words - 15.59
    fre = 206.835 - 1.015 * words / sents - 84.6 * syl / words
    return dict(words=words, sentences=sents, grade=round(fk, 1), ease=round(fre))


def blocks(d):
    """The resident-facing wording the page shows: the opinion first, then the chapters and what supports them."""
    p, f, ch = d["plain"], d["family"], d["chapters"]
    shown = {b for c in ch["chapters"] for b in c["family"]}
    cards = {x for c in ch["chapters"] for x in c["cards"]}
    out = {
        "Headline and the chapter headlines": [ch["headline"], ch["sub"]] + [c["hook"] for c in ch["chapters"]],
        "Plain words: why each chapter matters and the dates": [c["matters"]["text"] for c in ch["chapters"] if c.get("matters")] + [x["text"] for x in ch.get("dates", [])],
        "Plain words: the short version": [x["text"] for x in ch.get("short", [])] + [ch.get("short_close", "")],
        "Plain words: each chapter": [c["plain"]["text"] for c in ch["chapters"] if c.get("plain")],
        "Chapter points": [c["point"]["text"] for c in ch["chapters"]],
        "Chapter numbers and options": [x["n"] + " " + x["label"] for c in ch["chapters"] for x in c["stats"]] + [o["do"] + " " + o["why"] for c in ch["chapters"] for o in c["options"]],
        "Our view: thesis and how to read": [d["our_view"]["thesis"], d["our_view"]["how_to_read"], d["our_view"]["how_note"]],
        "Our view: tactic cards (plain line and parts)": [t["plain"] for t in d["our_view"]["tactics"]] + [p_["text"] for t in d["our_view"]["tactics"] for p_ in t["parts"]],
        "Our view: judgments and who acted": [t["judgment"] for t in d["our_view"]["tactics"]] + [d["our_view"]["who_lede"]] + [w["text"] for w in d["our_view"]["who"]] + [d["our_view"]["who_all"]["text"]],
        "Our view: their side, checks, limits, next steps": [t["their_side"] for t in d["our_view"]["tactics"]] + [t["check"] for t in d["our_view"]["tactics"]]
            + [x["text"] for x in d["our_view"]["tested"] + d["our_view"]["not_saying"] + d["our_view"]["should"]],
        "Finding cards in the chapters: plain sentence": [c["plain"] for c in d["cards"]["cards"] if c["id"] in cards and c.get("plain")],
        "Finding cards in the chapters: why it matters": [c["sowhat"] for c in d["cards"]["cards"] if c["id"] in cards and c.get("sowhat")],
        "Family: framing and statements shown": [f["lede"], f["definitions"]["so_what"], f["definitions"].get("example", "")] + [x["text"] for b in f["blocks"] if b["id"] in shown for x in b["facts"]],
        "Glossary definitions": [t["d"] for t in p["glossary"]["terms"]] + [t["d"] for t in ch["glossary_add"]],
        "What you can do": [s_["t"] for s_ in p["actions"]["steps"]] + p["actions"]["questions"],
        "Timeline guide": p["timeline_guide"]["steps"],
        "Chapters: their side, the record and our judgment": [c["their"]["text"] for c in ch["chapters"] if c.get("their")] + [r["text"] for c in ch["chapters"] for r in c.get("reply", [])]
            + [c["judgment"] for c in ch["chapters"] if c.get("judgment")],
        "Chapter 2: who worked the deal": [x["text"] for c in ch["chapters"] if c.get("deal") for x in c["deal"]["lines"]] + [c["deal"]["note"] for c in ch["chapters"] if c.get("deal")],
        "Their words beside the record": ([ch["say"]["lede"]] + [r["record"] for g in ch["say"]["groups"] for r in g["rows"]]) if ch.get("say") else [],
        "How to act on each option": [o["how"] for c in ch["chapters"] for o in c["options"] if o.get("how")],
        "What the Township posts": [d["records"]["lede"], d["records"]["grid_note"], d["records"]["grid_takeaway"]],
    }
    return out


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "site", "data", "site-data.json")
    d = json.load(open(path, encoding="utf-8"))
    bad = False
    print(f"{'block':44} {'words':>6} {'sent.':>6} {'grade':>6} {'ease':>5}")
    for name, texts in blocks(d).items():
        s = stats(texts)
        if not s:
            continue
        flag = "  <- above grade 11" if s["grade"] > 11 and not name.startswith("Cards: exact") else ""
        bad = bad or bool(flag)
        print(f"{name:44} {s['words']:>6} {s['sentences']:>6} {s['grade']:>6} {s['ease']:>5}{flag}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
