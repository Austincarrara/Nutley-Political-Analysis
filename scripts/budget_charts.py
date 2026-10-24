"""Draw the budget charts used in analysis/budget-and-tax-history.md from the research tables.

usage: python3 -I scripts/budget_charts.py

Reads research/budget-history.csv, research/audit-history.csv and research/introduced-vs-adopted.csv and writes
analysis/charts/levy-vs-cap.svg, analysis/charts/surplus-cycle.svg, analysis/charts/introduced-vs-adopted.svg and analysis/charts/cap-formula-2026.svg. The SVGs are static (a light chart surface is drawn behind the plot so they read the same on
a light or dark page), carry a title and description, and use only the figures in the CSV tables, which are the table view of each
chart. Colors are the first three slots of the validated categorical palette (blue, orange, aqua); every line is also labeled
directly, so no meaning depends on color alone.
"""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "charts")
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, MUTED, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
FONT = 'font-family="-apple-system, Segoe UI, Helvetica, Arial, sans-serif"'


def num(s):
    return float(s) if s not in ("", None) else None


def rows(name):
    return list(csv.DictReader(open(os.path.join(ROOT, "research", name), encoding="utf-8")))


class Chart:
    def __init__(self, w, h, x0, x1, y0, y1, left=70, right=190, top=64, bottom=48):
        self.w, self.h, self.x0, self.x1, self.y0, self.y1 = w, h, x0, x1, y0, y1
        self.l, self.r, self.t, self.b = left, right, top, bottom
        self.parts = []

    def X(self, x):
        return self.l + (x - self.x0) / (self.x1 - self.x0) * (self.w - self.l - self.r)

    def Y(self, y):
        return self.t + (self.y1 - y) / (self.y1 - self.y0) * (self.h - self.t - self.b)

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=13, fill=INK, anchor="start", weight="400"):
        s = s.replace("&", "&amp;")
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {FONT}>{s}</text>')

    def axes(self, xticks, yticks, yfmt):
        for v in yticks:
            y = self.Y(v)
            self.add(f'<line x1="{self.l}" x2="{self.w - self.r}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
            self.text(self.l - 8, y + 4, yfmt(v), 12, MUTED, "end")
        for v in xticks:
            self.text(self.X(v), self.h - self.b + 20, str(v), 12, MUTED, "middle")
        self.add(f'<line x1="{self.l}" x2="{self.w - self.r}" y1="{self.Y(self.y0):.1f}" y2="{self.Y(self.y0):.1f}" stroke="{MUTED}" stroke-width="1"/>')

    def line(self, pts, color, width=2.5, dash=None, markers=0):
        """pts is a list of (x, y) or None for a break in the line."""
        seg = []
        segs = []
        for p in pts:
            if p is None:
                if seg:
                    segs.append(seg)
                seg = []
            else:
                seg.append(p)
        if seg:
            segs.append(seg)
        for s in segs:
            if len(s) > 1:
                d = " ".join(f"{'M' if i == 0 else 'L'}{self.X(x):.1f},{self.Y(y):.1f}" for i, (x, y) in enumerate(s))
                da = f' stroke-dasharray="{dash}"' if dash else ""
                self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"{da}/>')
        if markers:
            for s in segs:
                for x, y in s:
                    self.add(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{markers / 2}" fill="{color}" stroke="{SURFACE}" stroke-width="2"/>')

    def svg(self, title, desc):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-labelledby="t d">'
                f'<title id="t">{title}</title><desc id="d">{desc}</desc>'
                f'<rect width="{self.w}" height="{self.h}" fill="{SURFACE}"/>')
        return head + "".join(self.parts) + "</svg>\n"


def levy_vs_cap():
    B = {int(r["year"]): r for r in rows("budget-history.csv")}
    years = list(range(2014, 2027))  # the sheets from 2014 on use one basis (municipal purposes, library tax separate)
    levy = [(y, num(B[y]["levy_municipal"]) / 1e6) for y in years]
    mx = [((y, num(B[y]["max_allowable_printed"]) / 1e6) if B[y]["max_allowable_printed"] else None) for y in years]  # no sheet is posted for 2018
    c = Chart(960, 540, 2014, 2026, 36, 50, top=84)
    c.text(c.l, 28, "Municipal levy and the maximum the cap sheet allows, 2014 to 2026", 17, INK, weight="600")
    c.text(c.l, 48, "Millions of dollars; the vertical axis starts at $36M. The library tax is separate.", 12, MUTED)
    c.text(c.l, 64, "The maximum is printed on each year's cap sheet and includes banked room applied; no sheet is posted for 2018.", 12, MUTED)
    c.axes(list(range(2014, 2027, 1)), list(range(36, 51, 2)), lambda v: f"${v}M")
    c.line(mx, ORANGE, 2.5, markers=8)
    c.line(levy, BLUE, 2.5, markers=8)
    c.text(c.X(2026) + 14, c.Y(48.85) - 2, "Maximum on the sheet", 13, INK, weight="600")
    c.text(c.X(2026) + 14, c.Y(48.85) + 14, "$48.8M (2026)", 12, MUTED)
    c.text(c.X(2026) + 14, c.Y(47.02) + 22, "Levy raised", 13, INK, weight="600")
    c.text(c.X(2026) + 14, c.Y(47.02) + 38, "$47.0M (2026)", 12, MUTED)
    for y in (2024, 2025):
        c.add(f'<line x1="{c.X(y):.1f}" x2="{c.X(y):.1f}" y1="{c.Y(42.83) + 10:.1f}" y2="{c.Y(38.4):.1f}" stroke="{MUTED}" stroke-width="1" stroke-dasharray="3 3"/>')
    c.text(c.X(2024) - 6, c.Y(38.0), "2024 and 2025: levy equals the maximum;", 12, INK, "end")
    c.text(c.X(2024) - 6, c.Y(38.0) + 15, "banked room of $1.78M and $0.03M applied", 12, INK, "end")
    return c.svg("Municipal levy and the maximum allowed by the cap sheet, 2014 to 2026",
                 "Line chart in millions of dollars. The levy was between $63,240 and $2.4 million below the sheet's maximum in 2014 to 2023, equal to it in 2024 and 2025, "
                 "and $1.8 million below it in 2026 ($47.0M against $48.8M).")


def surplus_cycle():
    A = {int(r["year"]): r for r in rows("audit-history.csv")}
    years = sorted(A)
    added = [(y, num(A[y]["fund_balance_added"]) / 1e6) for y in years]
    used = [(y, num(A[y]["fund_balance_utilized"]) / 1e6) for y in years]
    bal = [(y, num(A[y]["fund_balance_dec31"]) / 1e6) for y in years]
    c = Chart(960, 520, 2009, 2025, 3, 10)
    c.text(c.l, 28, "The surplus cycle: added each year, used in each year's budget, and the year-end balance", 17, INK, weight="600")
    c.text(c.l, 48, "Millions of dollars, Current Fund, from each year's audit; the vertical axis starts at $3M. 'Used' is the fund balance the budget counted as revenue that year.", 12, MUTED)
    c.axes(list(range(2009, 2026, 2)), [3, 4, 5, 6, 7, 8, 9, 10], lambda v: f"${v}M")
    c.line(bal, AQUA, 2.5, markers=8)
    c.line(added, BLUE, 2.5, markers=8)
    c.line(used, ORANGE, 2.5, markers=8)
    c.text(c.X(2025) + 14, c.Y(8.905) + 4, "Balance on Dec. 31", 13, INK, weight="600")
    c.text(c.X(2025) + 14, c.Y(8.905) + 20, "$8.9M (2025)", 12, MUTED)
    c.text(c.X(2025) + 14, c.Y(5.607) - 6, "Added that year", 13, INK, weight="600")
    c.text(c.X(2025) + 14, c.Y(5.607) + 10, "$5.6M (2025)", 12, MUTED)
    c.text(c.X(2025) + 14, c.Y(5.0) + 24, "Used in the budget", 13, INK, weight="600")
    c.text(c.X(2025) + 14, c.Y(5.0) + 40, "$5.0M (2025)", 12, MUTED)
    return c.svg("Current Fund surplus: added, used in the budget and year-end balance, 2009 to 2025",
                 "Line chart in millions of dollars. Each year the Township added between $3.8M and $5.9M to its surplus and used between $3.8M and $5.5M of it as budget revenue. "
                 "The year-end balance rose from $5.1M in 2009 to $8.9M in 2025.")


def introduced_vs_adopted():
    R = {int(r["year"]): r for r in rows("introduced-vs-adopted.csv")}
    years = list(range(2016, 2027))
    c = Chart(960, 520, 2015.5, 2026.5, 0, 2.6, left=70, right=30, top=84)
    c.text(c.l, 28, "How much the municipal levy was cut between introduction and adoption, 2016 to 2026", 17, INK, weight="600")
    c.text(c.l, 48, "Millions of dollars: the levy in the budget first introduced, less the levy finally adopted (municipal levy only, library tax separate).", 12, MUTED)
    c.text(c.l, 64, "Cuts were made by resolutions amending the introduced budget. In 2018 the introduced budget is a poor scan and was not compared.", 12, MUTED)
    c.axes(years, [0, 0.5, 1.0, 1.5, 2.0, 2.5], lambda v: f"${v:.1f}M")
    half = 0.3
    for y in years:
        if y not in R:
            c.text(c.X(y), c.Y(0) - 24, "not", 12, MUTED, "middle")
            c.text(c.X(y), c.Y(0) - 10, "compared", 12, MUTED, "middle")
            continue
        r = R[y]
        cut = -num(r["levy_change"]) / 1e6
        if cut <= 0:
            c.text(c.X(y), c.Y(0) - 10, "no change", 12, MUTED, "middle")
            continue
        x0, x1, ytop, ybase = c.X(y - half), c.X(y + half), c.Y(cut), c.Y(0)
        c.add(f'<path d="M{x0:.1f},{ybase:.1f} L{x0:.1f},{ytop + 4:.1f} Q{x0:.1f},{ytop:.1f} {x0 + 4:.1f},{ytop:.1f} L{x1 - 4:.1f},{ytop:.1f} Q{x1:.1f},{ytop:.1f} {x1:.1f},{ytop + 4:.1f} L{x1:.1f},{ybase:.1f} Z" fill="{BLUE}"/>')
        c.text(c.X(y), ytop - 22, f"${cut:.2f}M", 13, INK, "middle", "600")
        c.text(c.X(y), ytop - 7, f"{num(r['levy_change_pct']):.1f}%".replace("-", "\u2212"), 12, MUTED, "middle")
    cuts = sum(1 for r in R.values() if num(r["levy_change"]) < 0)
    return c.svg("Municipal levy: amount cut between introduction and adoption, 2016 to 2026",
                 f"Bar chart in millions of dollars. In {cuts} of the {len(R)} compared years the levy was cut after introduction: "
                 + ", ".join(f"{y} by ${-num(R[y]['levy_change']) / 1e6:.2f}M" for y in sorted(R) if num(R[y]["levy_change"]) < 0)
                 + ". In 2016, 2020 and 2026 the levy did not change. The 2018 introduced budget was not compared.")


def cap_formula():
    r = {int(x["year"]): x for x in rows("budget-history.csv")}[2026]
    base, adj, excl, newr = (num(r[k]) / 1e6 for k in ("net_prior_base", "adj_levy_before_exclusions", "exclusions_net", "new_ratables_adjustment"))
    mx, levy = num(r["max_allowable_printed"]) / 1e6, num(r["levy_on_sheet"]) / 1e6
    two = adj - base
    c = Chart(960, 330, 0, 50, 0, 1, left=40, right=150, top=80, bottom=20)
    c.text(c.l, 28, "What the 2026 cap formula allows, and what the Commissioners adopted", 17, INK, weight="600")
    c.text(c.l, 48, "Millions of dollars, municipal levy only; the bars start at zero. Source: the 2026 cap sheet (research/budget-history.csv).", 12, MUTED)
    bh, y1, y2 = 34, 100, 190
    for v in range(0, 51, 10):
        x = c.X(v)
        c.add(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y1 - 10}" y2="{y2 + bh + 10}" stroke="{GRID}" stroke-width="1"/>')
        c.text(x, y2 + bh + 28, f"${v}M", 12, MUTED, "middle")
    x = 0.0
    for w, col in ((base, BLUE), (two + newr, AQUA), (excl, ORANGE)):
        c.add(f'<rect x="{c.X(x):.1f}" y="{y1}" width="{max(c.X(x + w) - c.X(x) - 2, 1):.1f}" height="{bh}" fill="{col}"/>')
        x += w
    c.text(c.X(mx) + 8, y1 + 15, "Maximum allowed", 13, INK, "start", "600")
    c.text(c.X(mx) + 8, y1 + 31, f"${mx:.2f}M", 12, MUTED)
    c.add(f'<rect x="{c.X(0):.1f}" y="{y2}" width="{c.X(levy) - c.X(0):.1f}" height="{bh}" fill="{BLUE}"/>')
    c.add(f'<rect x="{c.X(levy):.1f}" y="{y2}" width="{c.X(mx) - c.X(levy):.1f}" height="{bh}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    c.text(c.X(mx) + 8, y2 + 15, "Levy adopted", 13, INK, "start", "600")
    c.text(c.X(mx) + 8, y2 + 31, f"${levy:.2f}M", 12, MUTED)
    c.text(c.X((levy + mx) / 2), y2 - 8, f"unused room ${mx - levy:.2f}M", 12, MUTED, "middle")
    leg = [(BLUE, f"2025 levy, ${base:.2f}M"), (AQUA, f"2% increase and new construction, ${two + newr:.2f}M"),
           (ORANGE, f"Exclusions (health insurance, pensions, debt service), ${excl:.2f}M")]
    lx, ly = c.l, 292
    for col, label in leg:
        c.add(f'<rect x="{lx}" y="{ly - 11}" width="12" height="12" rx="2" fill="{col}"/>')
        c.text(lx + 18, ly, label, 12, INK)
        lx += 18 + 6.6 * len(label) + 22
    return c.svg("What the 2026 levy cap formula allows against the levy adopted",
                 f"Two horizontal bars in millions of dollars. The first is the maximum the 2026 cap sheet allows, ${mx:.2f}M, made of the 2025 levy of ${base:.2f}M, "
                 f"${two + newr:.2f}M for the 2% increase and new construction and ${excl:.2f}M of exclusions. The second is the levy adopted, ${levy:.2f}M, "
                 f"leaving ${mx - levy:.2f}M of the allowance unused.")


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("levy-vs-cap.svg", levy_vs_cap), ("surplus-cycle.svg", surplus_cycle), ("introduced-vs-adopted.svg", introduced_vs_adopted), ("cap-formula-2026.svg", cap_formula)):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(fn())
        print("wrote", os.path.join("analysis", "charts", name))


if __name__ == "__main__":
    main()
