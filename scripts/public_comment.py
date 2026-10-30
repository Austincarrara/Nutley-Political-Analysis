"""What residents raise at Board of Commissioners meetings, from the posted verbatim minutes.

Members of the public speak in the transcripts under labels such as "MS. <surname>:" after stating their name and
address. This script takes every such turn, leaves out officials, the Township's lawyers and consultants and
developers' representatives who speak under the same kind of label, and tags each turn with the topics its words
match. A topic counts once per meeting. Names and addresses are not stored: the output holds counts, dates and the
document link, so any count can be checked against the transcript.

This is our classification of the words (grade C). It measures what was said at the microphone at the meetings
whose minutes are posted (35 of the 141 meetings since 2021 have none), not what residents think in general.

usage: python3 -I scripts/public_comment.py WORK_DIR   (WORK_DIR holds the meeting-file cache built by fetch_sources.py)
writes research/public-comment-topics.csv and research/public-comment-by-year.csv
"""
import collections
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cache_tool as C  # noqa: E402

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "research")
# speak under "MR./MS. <surname>:" but are not members of the public: Township Attorneys (current and former),
# outside counsel, planners and redevelopment presenters, commissioners addressed without title, the Clerk
NOT_PUBLIC = {"BRUNO", "GENITEMPO", "INGLESINO", "REINER", "DIAZ", "KOZYRA", "PETTAS", "SCARPELLI", "EVANS", "KELLY",
              "TUCCI", "PETRACCO", "MCGLONE", "OTOOLE", "O'TOOLE", "RAJA", "BARTLETT", "KIRK", "STRUMOLO", "LUZZI", "BRESCIA", "HARRIS"}  # BRESCIA, HARRIS: the revaluation firm (Appraisal Systems), Dec 20, 2022
TOPICS = [
    ("Taxes and the budget", r"\btax(es)?\b|\bbudget|\blevy\b|assessment|revaluation"),
    ("Development and redevelopment", r"redevelop|\bON3\b|roche|prism|warehouse|data cent|apartment|\bPILOT|developer|\bdensity"),
    ("Traffic, parking and speeding", r"traffic|parking|speed(ing|ers)?\b|crosswalk|stop sign|\btrucks?\b"),
    ("Contracts, bids and lawyers' fees", r"\bcontract|no-bid|\bbid(s|ding)?\b|vendor|change order|legal fees|attorney'?s? fees|pay-to-play"),
    ("Records, minutes and transparency", r"\bOPRA\b|the minutes\b|minutes (of|from|for) (the|this|that|last)|meeting minutes|transparen|public record|closed session|executive session|recordings?\b"),
    ("Parks, fields and trees", r"\btrees?\b|\bparks?\b|\bfields?\b|\bturf\b|\boval\b|playground|\bpool\b"),
    ("Schools and the Board of Education", r"\bschools?\b|board of ed|\bBOE\b|preschool|teachers?\b"),
    ("Police, fire and safety", r"\bpolice\b|fire department|firefight|\bcrime\b|ambulance|\bEMS\b|unsafe|safety"),
    ("Flooding and stormwater", r"flood|storm ?water|drainage|\bdrains?\b|basement|\bIda\b"),
    ("Water and sewer", r"water bill|water rate|\bsewer|water meter|water main"),
    ("Garbage and recycling", r"garbage|recycl|\btrash\b|sanitation"),
    ("Conflicts, recusal and ethics", r"conflict of interest|\brecus|abstain|nepotism|\bethics?\b|\brelatives\b"),
    ("Spills and contamination", r"oil spill|contaminat|chemical|\btar\b|pollut"),
    ("777 Bloomfield Avenue", r"\b777\b|seven seventy-seven"),
]
ADDRESS = re.compile(r"\b\d{1,5}\s+(?:[A-Z][a-z]+\s){1,3}(?:Street|St|Avenue|Ave|Lane|Place|Road|Drive|Court|Terrace|Parkway|Park|Way|Boulevard|Blvd|Circle|Hill|Heights)\b\.?")
CUT = re.compile(r"\b(MAYOR|COMMISSIONER|DEPUTY MAYOR|MADAM CLERK|THE CLERK|COMMISSION ER)\b[A-Z .]*:|\b(MR|MS|MRS|MISS|DR)\. ?[A-Z][A-Z'\-]+:")


def main():
    work = sys.argv[1]
    idx, meta = C.load_index(work, "all"), C.meeting_meta(work)
    docs = sorted((m["date"], u) for u, m in meta.items() if m["body"] == "Board of Commissioners" and m["kind"].startswith("minute") and u in idx)
    hits = collections.defaultdict(set)          # topic -> meetings
    turns = collections.Counter()                # topic -> resident turns
    by_year = collections.defaultdict(collections.Counter)
    first = {}
    with_public = set()
    for date, u in docs:
        t = re.sub(r"\s+", " ", C.doc_text(work, idx[u]))
        t = re.sub(r"\b\d{1,2} (?=[A-Z])", " ", t)  # transcript line numbers
        for m in re.finditer(r"\b(MR|MS|MRS|MISS|DR)\. ?([A-Z][A-Z'\-]+):", t):
            if m.group(2) in NOT_PUBLIC:
                continue
            nxt = CUT.search(t, m.end())
            said = t[m.end(): nxt.start() if nxt else m.end() + 3000]
            # drop the speaker's own name-and-address introduction, so a street name is not read as a topic
            said = ADDRESS.sub(" ", said[:220]) + said[220:]
            with_public.add(u)
            for name, rx in TOPICS:
                if re.search(rx, said, re.I):
                    turns[name] += 1
                    if u not in hits[name]:
                        hits[name].add(u); by_year[name][date[:4]] += 1
                        first.setdefault(name, (date, u))
    n = len(docs)
    out = [dict(topic=name, meetings=len(hits[name]), share_of_meetings_with_public_comment=f"{100 * len(hits[name]) / max(1, len(with_public)):.0f}",
                resident_turns=turns[name], first_meeting=first.get(name, ("", ""))[0], first_meeting_url=first.get(name, ("", ""))[1], grade="C")
           for name, _ in TOPICS]
    out.sort(key=lambda r: -r["meetings"])
    with open(os.path.join(R, "public-comment-topics.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    years = sorted({d[:4] for d, _ in docs})
    with open(os.path.join(R, "public-comment-by-year.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["topic"] + years)
        for r in out:
            w.writerow([r["topic"]] + [by_year[r["topic"]].get(y, 0) for y in years])
        w.writerow(["(minutes posted)"] + [sum(1 for d, _ in docs if d[:4] == y) for y in years])
    print(f"{n} Board minutes read; {len(with_public)} with at least one member of the public speaking")
    for r in out:
        print(f"  {r['topic']:38} {r['meetings']:3} meetings ({r['share_of_meetings_with_public_comment']}%)  {r['resident_turns']:4} turns")


if __name__ == "__main__":
    main()
