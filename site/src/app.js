(function () {
"use strict";
const D = JSON.parse(document.getElementById("site-data").textContent);
const $ = (sel, root) => (root || document).querySelector(sel);
const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));
const SVGNS = "http://www.w3.org/2000/svg";

/* ---------- DOM helpers (all text goes in through textContent) ---------- */
function build(el, attrs, kids) {
  if (attrs) for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === "class") el.setAttribute("class", v);
    else if (k === "on") for (const [ev, fn] of Object.entries(v)) el.addEventListener(ev, fn);
    else el.setAttribute(k, v === true ? "" : v);
  }
  for (const kid of kids.flat(Infinity)) {
    if (kid == null || kid === false) continue;
    el.append(kid.nodeType ? kid : document.createTextNode(String(kid)));
  }
  return el;
}
const h = (tag, attrs, ...kids) => build(document.createElement(tag), attrs, kids);
const sv = (tag, attrs, ...kids) => build(document.createElementNS(SVGNS, tag), attrs, kids);

/* ---------- formatting ---------- */
const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const f0 = (v) => "$" + Math.round(v).toLocaleString("en-US");
const usdM = (v) => "$" + (v / 1e6).toFixed(1) + "M";
const compact = (v) => v >= 1e6 ? "$" + (v / 1e6).toFixed(v >= 1e7 ? 0 : 1) + "M" : v >= 1e3 ? "$" + (v / 1e3).toFixed(v >= 1e4 ? 0 : 1).replace(/\.0$/, "") + "k" : "$" + Math.round(v);
const fd = (iso) => { if (!iso) return ""; const [y, m, d] = iso.slice(0, 10).split("-").map(Number); return MON[m - 1] + " " + d + ", " + y; };
const fm = (ym) => { const [y, m] = ym.split("-"); return MON[+m - 1] + " " + y; };
const pct = (v) => Math.round(v) + "%";
const day = (iso) => new Date(iso.slice(0, 10) + "T00:00:00");
const GT = { A: "A: official record", B: "B: a party’s own statement or the press, not an official record", C: "C: our count, check or reading of official records", D: "D: a lead only" };
// B and D carry a visible label, so nothing unconfirmed can pass for a confirmed point
const GTAG = { B: "not an official record", D: "lead only, not confirmed" };
const gradeChip = (g) => { const c = h("span", { class: "grade g-" + g, title: GT[g] || g }, g); return GTAG[g] ? h("span", { class: "gwrap" }, c, h("span", { class: "gtag" }, GTAG[g])) : c; };
const grades = (list) => h("span", { class: "grades" }, list.map(([g, what]) => h("span", { class: "g" }, gradeChip(g), what)));
const evBtn = (id) => h("button", { class: "ev", type: "button", "data-ev": id, "aria-label": "Open the record " + id }, id);
const dayDiff = (a, b) => Math.round((day(a) - day(b)) / 86400000);

/* ---------- tooltip ---------- */
const tip = $("#tip");
function showTip(clientX, clientY, nodes) {
  tip.replaceChildren(...nodes.flat().map((n) => (n.nodeType ? n : document.createTextNode(String(n)))));
  tip.classList.add("on");
  const r = tip.getBoundingClientRect(), pad = 14;
  let x = clientX + pad, y = clientY + pad;
  if (x + r.width > innerWidth - 8) x = clientX - r.width - pad;
  if (y + r.height > innerHeight - 8) y = clientY - r.height - pad;
  tip.style.left = Math.max(8, x) + "px"; tip.style.top = Math.max(8, y) + "px";
}
const hideTip = () => tip.classList.remove("on");
function tipOn(el, makeNodes) {
  el.addEventListener("pointermove", (e) => showTip(e.clientX, e.clientY, makeNodes(e)));
  el.addEventListener("pointerleave", hideTip);
  el.addEventListener("focus", () => { const r = el.getBoundingClientRect(); showTip(r.left + r.width / 2, r.top + r.height, makeNodes()); });
  el.addEventListener("blur", hideTip);
}

/* ---------- drawer ---------- */
const drawer = $("#drawer"), dBody = $("#drawer-body"), dTitle = $("#drawer-title"), dBack = $("#drawer-back"), scrim = $("#scrim");
let dStack = [], lastFocus = null;
function showDrawer(title, nodes, push) {
  if (push !== false) dStack.push({ title, nodes });
  dTitle.textContent = title;
  dBody.replaceChildren(...nodes);
  dBody.scrollTop = 0;
  dBack.hidden = dStack.length < 2;
  if (!drawer.classList.contains("open")) { lastFocus = document.activeElement; }
  drawer.classList.add("open"); drawer.setAttribute("aria-hidden", "false"); scrim.classList.add("on");
  hideTip();
  $("#drawer-close").focus({ preventScroll: true });
}
function closeDrawer() {
  drawer.classList.remove("open"); drawer.setAttribute("aria-hidden", "true"); scrim.classList.remove("on"); dStack = [];
  if (lastFocus && document.contains(lastFocus)) lastFocus.focus({ preventScroll: true });
}
dBack.addEventListener("click", () => { dStack.pop(); const t = dStack[dStack.length - 1]; if (t) showDrawer(t.title, t.nodes, false); });
$("#drawer-close").addEventListener("click", closeDrawer);
scrim.addEventListener("click", closeDrawer);
document.addEventListener("keydown", (e) => { if (e.key === "Escape" && drawer.classList.contains("open")) closeDrawer(); });
const kv = (pairs) => h("dl", { class: "kv" }, pairs.filter((p) => p[1] != null && p[1] !== "").map(([k, v]) => [h("dt", null, k), h("dd", null, v)]));
const extLink = (href, text) => h("a", { href, target: "_blank", rel: "noopener noreferrer" }, text + " ↗");

function evidenceNodes(e) {
  const k = [h("div", { class: "grades" }, gradeChip(e.grade), h("span", null, [e.date, e.who].filter(Boolean).join(" · ")))];
  if (e.what) k.push(h("p", { class: "small" }, e.what));
  if (e.quote) k.push(h("blockquote", { class: "q" }, "“" + e.quote + "”"));
  if (e.vote) k.push(h("p", null, h("b", null, "Recorded: "), e.vote));
  if (e.url) k.push(h("p", null, extLink(e.url, "Open the source document")));
  if (e.note) k.push(h("div", { class: "mynote" }, h("b", null, "My note"), e.note));
  k.push(h("p", { class: "small muted" }, "Row " + e.id + " in research/" + e.table));
  return k;
}
function openEvidence(id) {
  const e = D.evidence[id];
  if (e) showDrawer("Record " + id, evidenceNodes(e));
}
/* any chart mark can open its own sources: the records behind it, and links to the documents themselves */
function openSources(title, refs, links, lead) {
  const nodes = [];
  if (lead) nodes.push(...(Array.isArray(lead) ? lead : [h("p", null, lead)]));
  if (links && links.length) nodes.push(h("ul", { class: "src-links" }, links.map(([label, url]) => h("li", null, extLink(url, label)))));
  (refs || []).forEach((id) => { const e = D.evidence[id]; if (e) nodes.push(h("section", { class: "src-item" }, h("h4", null, "Record " + id), ...evidenceNodes(e))); });
  if (!nodes.length) nodes.push(h("p", null, "No separate record for this mark."));
  showDrawer(title, nodes);
}
function srcMark(el, title, refs, links, lead) {
  el.setAttribute("tabindex", "0"); el.setAttribute("role", "button"); el.classList.add("srcable");
  el.setAttribute("aria-label", title + ". Open its sources.");
  const go = () => { hideTip(); openSources(title, refs, links, lead); };
  el.addEventListener("click", go);
  el.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  return el;
}
document.addEventListener("click", (ev) => {
  const b = ev.target.closest("[data-ev]");
  if (b) { ev.preventDefault(); openEvidence(b.getAttribute("data-ev")); }
});

/* ---------- section 1: six numbers ---------- */
function renderTiles() {
  const host = $("#tiles");
  D.summary.forEach((t) => host.append(h("a", { class: "tile", href: "#" + t.to },
    h("div", { class: "v" }, t.value), h("div", { class: "l" }, t.label), h("div", { class: "s" }, t.sub), grades(t.grades))));
  $("#through").textContent = "Data through " + fd(D.meta.through) + ". Bill lists run " + fd(D.meta.bill_lists[0]) + " to " + fd(D.meta.bill_lists[1]) + ".";
}

/* ---------- section 2: how it fits together ---------- */
function renderSchematic() {
  const box = (x, y, w, hh, t1, t2, main) => {
    const g = sv("g", null, sv("rect", { class: "sch-box" + (main ? " main" : ""), x, y, width: w, height: hh, rx: 8 }));
    const lines = [].concat(t1), sub = t2 ? [].concat(t2) : [];
    const total = lines.length + sub.length, lh = 15, y0 = y + hh / 2 - ((total - 1) * lh) / 2 + 4;
    lines.forEach((t, i) => g.append(sv("text", { class: "sch-t", x: x + w / 2, y: y0 + i * lh, "text-anchor": "middle" }, t)));
    sub.forEach((t, i) => g.append(sv("text", { class: "sch-s", x: x + w / 2, y: y0 + (lines.length + i) * lh - 1, "text-anchor": "middle" }, t)));
    return g;
  };
  const svg = sv("svg", { viewBox: "0 0 360 426", role: "img", "aria-labelledby": "sch-t sch-d" },
    sv("title", { id: "sch-t" }, "How Nutley’s government and its money fit together"),
    sv("desc", { id: "sch-d" }, "Voters elect five commissioners who vote together as the Board. Each commissioner runs a department that pays suppliers, and has a campaign committee that receives gifts from donors. The Board votes each award to a supplier. A State rule links a firm that is on both the donor list and the supplier list."),
    sv("defs", null,
      sv("marker", { id: "ah", viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: "auto-start-reverse" }, sv("path", { d: "M0,0 L10,5 L0,10 z", fill: "var(--ink2)" })),
      sv("marker", { id: "ao", viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: "auto-start-reverse" }, sv("path", { d: "M0,0 L10,5 L0,10 z", fill: "var(--orange)" }))),
    box(115, 6, 130, 32, "Nutley voters"),
    sv("path", { class: "sch-arrow", d: "M180,38 V76", "marker-end": "url(#ah)" }),
    sv("text", { class: "sch-l", x: 188, y: 62 }, "elect"),
    box(40, 76, 304, 56, "The Board = five commissioners", "vote together on awards, ordinances and bills", true),
    sv("path", { class: "sch-arrow", d: "M112,132 V176", "marker-end": "url(#ah)" }),
    sv("path", { class: "sch-arrow", d: "M272,132 V176", "marker-end": "url(#ah)" }),
    box(40, 176, 144, 56, ["Each commissioner", "runs a department"]),
    box(200, 176, 144, 56, ["Each has a", "campaign committee"]),
    sv("path", { class: "sch-arrow", d: "M112,232 V300", "marker-end": "url(#ah)" }),
    sv("text", { class: "sch-l", x: 120, y: 270 }, "pays the bills"),
    sv("path", { class: "sch-arrow", d: "M272,300 V232", "marker-end": "url(#ah)" }),
    sv("text", { class: "sch-l", x: 280, y: 270 }, "give to"),
    box(40, 300, 144, 52, ["Suppliers and", "professionals"]),
    box(200, 300, 144, 52, ["Donors:", "people, firms, unions"]),
    sv("path", { class: "sch-arrow", d: "M40,104 H26 V326 H40", "marker-end": "url(#ah)" }),
    sv("text", { class: "sch-l", x: 14, y: 215, transform: "rotate(-90 14 215)", "text-anchor": "middle" }, "the Board votes each award"),
    sv("path", { class: "sch-rule", d: "M272,352 V388 H112 V352", "marker-start": "url(#ao)", "marker-end": "url(#ao)" }),
    sv("text", { class: "sch-t", x: 192, y: 410, "text-anchor": "middle" }, "A State rule links a firm on both lists"));
  $("#schematic").append(svg);
  const seats = $("#seats");
  D.committees.committees.forEach((c) => seats.append(h("div", { class: "seat" }, h("b", null, c.surname), c.dept, c.tag ? h("div", null, h("span", { class: "tag" }, c.tag)) : null)));
}

/* ---------- section 3: money out ---------- */
function bars(host, rows, max, fmt, cls) {
  host.replaceChildren(h("div", { class: "bars" + (cls ? " " + cls : "") }, rows.map((r) => h("div", { class: "bar-row" },
    h("span", null, r.label), h("div", { class: "track" }, h("div", { class: "fill", style: "width:" + (100 * r.value / max) + "%" })), h("span", { class: "val" }, fmt(r.value))))));
}
function renderMoney() {
  const M = D.money;
  $("#money-lede").textContent = "The Township’s bill lists show " + usdM(M.total) + " paid out between " + fd(M.first) + " and " + fd(M.last) + ". Most of it passes straight through to someone else.";
  const colors = ["var(--seg-dark)", "var(--seg-mid)", "var(--blue)"], ink = ["var(--on-seg-dark)", "var(--ink)", "var(--on-blue)"];
  const bar = h("div", { class: "per100", role: "img", "aria-label": "Of every $100 paid out: " + M.split.map((s) => "$" + s.per100 + " " + s.label).join("; ") },
    M.split.map((s, i) => h("div", { class: "seg", style: "flex:" + s.amount + " 1 0;background:" + colors[i] + ";color:" + ink[i] }, "$" + s.per100)));
  const key = h("div", { class: "key" }, M.split.map((s, i) => h("div", null, h("span", { class: "sw", style: "background:" + colors[i] }),
    h("b", null, "$" + s.per100 + " of every $100"), s.label + " · " + usdM(s.amount))));
  $("#per100").append(h("h3", null, "Of every $100 paid out"), bar, key);
  const sup = M.split[2];
  $("#sections-h").textContent = "Where the " + usdM(sup.amount) + " to suppliers and individuals was booked";
  const rows = M.sections.slice().sort((a, b) => b.amount - a.amount).map((s) => ({ label: s.label, value: s.amount }));
  bars($("#sections"), rows, rows[0].value, usdM, "ctx");
  const list = $("#suppliers"), maxS = M.suppliers[0].total;
  $("#sup-h").textContent = M.top_title;
  const more = h("ol", { class: "sup", start: "6" });
  list.after(h("details", { class: "sup-more" }, h("summary", null, "Show suppliers 6 to " + M.suppliers.length), more));
  M.suppliers.forEach((p, i) => (i < 5 ? list : more).append(h("li", { class: p.focus ? "focus" : null }, h("button", { type: "button", on: { click: () => openSupplier(p) } },
    h("div", { class: "r1" }, h("span", { class: "nm" }, (i + 1) + ". " + p.name), h("span", { class: "amt" }, f0(p.total))),
    h("div", { class: "bar" }, h("i", { style: "width:" + (100 * p.total / maxS) + "%" })),
    h("div", { class: "r3" }, h("span", null, p.section), p.how.map(([t, n]) => h("span", { class: "chip" + (t.startsWith("No award") ? " warn" : "") + (t === "No-bid" ? " nobid" : "") }, n ? t + " " + n : t)))),
    p.focus ? h("p", { class: "sup-note" }, p.focus.note, " ", evs(p.focus.refs)) : null)));
  const c = M.coverage;
  $("#coverage").textContent = c.with_award_item + " of the " + c.suppliers_100k + " suppliers paid $100,000 or more (" + usdM(c.dollars_with_award_item) + " of " + usdM(c.dollars_100k) + ") have an award item in the Board’s agendas. " +
    c.without + " (" + usdM(c.dollars_without) + ", including the $9.03M building purchase, which has its own ordinance) do not. Many of those are probably vehicle and equipment purchases under cooperative or State contracts, which the Board approves in general terms; the bill lists cannot say which.";
}
function openSupplier(p) {
  const k = [kv([["Paid", f0(p.total) + " from " + fd(p.first) + " to " + fd(p.last)], ["Booked mostly under", p.section], ["Award items found", String(p.award_items)],
    ["How chosen", p.how.map(([t, n]) => (n ? t + " " + n : t)).join("; ")], ["Introduced by", p.sponsors || "no award item found"], ["Owner", p.owner || "not looked up"]]),
    h("p", { class: "small" }, "From the Township’s bill lists and my reading of the agenda and resolution wording (research/vendor-summary.csv). “How chosen” is a count of new award items, not a finding about any one of them.")];
  showDrawer(p.name, k);
}

/* ---------- section 4: campaign money ---------- */
const CLASS_COLOR = { "Individuals": "var(--blue)", "Businesses": "var(--orange)", "PACs and unions": "var(--aqua)", "Party and other candidates’ funds": "var(--yellow)", "The candidate’s own money": "var(--seg-dark)", "Lump sums, type not stated": "var(--seg-mid)" };
const LABEL_COLOR = { "Individuals": "var(--on-blue)", "Businesses": "#14130f", "PACs and unions": "#14130f", "Party and other candidates’ funds": "#14130f", "The candidate’s own money": "var(--on-seg-dark)", "Lump sums, type not stated": "var(--ink)" };
function renderCommittees() {
  const C = D.committees, host = $("#comm-in"), max = Math.max(...C.committees.map((c) => c.money_in));
  const legend = $("#comm-legend");
  legend.replaceChildren(); $("#comm-callouts").replaceChildren();
  C.in_order.forEach((k) => legend.append(h("span", null, h("i", { class: "sw", style: "background:" + CLASS_COLOR[k] }), k)));
  host.replaceChildren();
  const W = host.getBoundingClientRect().width || 320;
  C.committees.forEach((c) => {
    const segs = C.in_order.filter((k) => c.classes[k] > 0);
    const top = segs.reduce((a, k) => (c.classes[k] > c.classes[a] ? k : a), segs[0]);
    const stack = h("div", { class: "stack", style: "width:" + (100 * c.money_in / max) + "%", role: "group", "aria-label": c.surname + " committee, money in" },
      segs.map((k) => {
        const v = c.classes[k], px = (W * v) / max;
        const seg = h("div", { class: "seg", tabindex: "0", style: "flex:" + v + " 1 0;background:" + CLASS_COLOR[k], "aria-label": c.surname + ": " + k + " " + f0(v) + ", " + pct(100 * v / c.money_in) + " of " + f0(c.money_in) },
          (k === top && px > 74) ? h("span", { style: "position:absolute;inset:0;display:flex;align-items:center;padding-left:8px;font:600 .75rem var(--sans);color:" + LABEL_COLOR[k] }, compact(v)) : null);
        tipOn(seg, () => [h("b", null, f0(v)), " " + k, h("br"), c.surname + ": " + pct(100 * v / c.money_in) + " of " + f0(c.money_in)]);
        return seg;
      }));
    host.append(h("div", { class: "cm-row" }, h("div", { class: "cap" }, h("b", null, c.surname + " · " + c.dept + (c.tag ? " (" + c.tag + ")" : "")), h("span", null, f0(c.money_in) + " in " + c.gifts + " gifts")), stack));
  });
  // table twin
  const th = ["Committee", "Gifts", "Total"].concat(C.in_order);
  $("#comm-in-table").replaceChildren(h("table", null, h("thead", null, h("tr", null, th.map((t, i) => h("th", { class: i ? "n" : "" }, t)))),
    h("tbody", null, C.committees.map((c) => h("tr", null, h("td", null, c.surname), h("td", { class: "n" }, String(c.gifts)), h("td", { class: "n" }, f0(c.money_in)), C.in_order.map((k) => h("td", { class: "n" }, c.classes[k] ? f0(c.classes[k]) : "–")))))));
  // money out
  const out = $("#comm-out");
  const oh = ["Committee", "Spent"].concat(C.out_order);
  out.replaceChildren(h("table", null, h("thead", null, h("tr", null, oh.map((t, i) => h("th", { class: i ? "n" : "" }, t)))),
    h("tbody", null, C.committees.map((c) => h("tr", null, h("td", null, c.surname), h("td", { class: "n" }, f0(c.money_out)),
      C.out_order.map((k) => h("td", { class: "n cell-bar", style: "--p:" + (100 * c.uses[k] / c.money_out).toFixed(1) + "%" }, c.uses[k] ? f0(c.uses[k]) : "–")))))));
  if (!$("#comm-out-hint")) out.after(h("p", { class: "hint", id: "comm-out-hint" }, "Swipe the table sideways to see every use."));
  const call = $("#comm-callouts");
  const cards = D.cards.cards, find = (id) => cards.find((c) => c.id === id);
  [["L3", "Lump sums hide donors"], ["L4", "Township employees as donors"], ["L6", "One PAC, one committee"], ["G5", "One printer, five campaigns and the Township"]].forEach(([id, t]) =>
    call.append(h("div", { class: "callout" }, h("b", null, t), find(id).scale + " ", h("a", { href: "#card-" + id }, "See the card"))));
}

/* ---------- section 5: names on both lists ---------- */
function openGift(g, c) {
  const k = [kv([["Date", fd(g.date)], ["Amount", f0(g.amount)], ["Recipient", "Commissioner " + g.to + "’s campaign committee"], ["Donor, as filed", g.donor], ["Donor type", g.donor_type],
    ["Employer, as filed", g.employer], ["Tied to this firm by", g.basis + " (" + g.strength + "): grade C"]]),
    h("blockquote", { class: "q" }, g.text), h("p", null, extLink(g.link, "Open the ELEC record")),
    h("p", { class: "small" }, "The ELEC row is a filing (A). The step from this donor name to the Township’s supplier is a name or employer match (C); the record cannot say whether they are the same legal entity.")];
  showDrawer("Gift: " + f0(g.amount) + " to " + g.to, k);
}
function openAward(c, a) {
  const giftsById = Object.fromEntries(c.gifts.map((g) => [g.id, g]));
  const gl = (ids) => ids.length ? h("div", { class: "rows", style: "display:grid;gap:6px" }, ids.map((i) => { const g = giftsById[i]; return h("button", { class: "btn", type: "button", on: { click: () => openGift(g, c) } }, fd(g.date) + " · " + f0(g.amount) + " · " + g.donor); })) : "none in the data";
  const k = [kv([["Adopted", fd(a.vote)], ["Introduced by", "Commissioner " + a.sponsor + " (" + a.dept + ")"],
    ["Ceiling", a.amount == null ? "not stated in the item I read" : f0(a.amount) + (a.over ? ", over the $17,500 line" : ", at or under the $17,500 line")],
    ["Term", a.start ? fd(a.start) + " to " + fd(a.end) : "not stated in the item I read"], ["Process, as labelled", a.process],
    ["Gifts in the 12 months before the vote", gl(a.gifts_before)], ["Gifts inside the term", a.start ? gl(a.gifts_inside) : "term not known"]])];
  if (a.title) k.push(h("p", { class: "small" }, h("b", null, "Agenda title: "), a.title));
  if (a.recital && D.evidence[a.recital]) { const e = D.evidence[a.recital]; k.push(h("div", null, h("p", { class: "small" }, h("b", null, "What the resolution says about gifts "), evBtn(a.recital)), h("blockquote", { class: "q" }, "“" + e.quote + "”"))); }
  const links = [a.doc ? extLink(a.doc, "Resolution document") : null, a.agenda ? extLink(a.agenda, "Meeting agenda") : null].filter(Boolean);
  if (links.length) k.push(h("p", null, links.map((l, i) => [i ? "  ·  " : "", l])));
  showDrawer("Resolution " + a.res, k);
}
function drawTimeline(host, c) {
  host.replaceChildren();
  const W = Math.max(300, Math.floor(host.getBoundingClientRect().width || 340)), narrow = W < 520;
  const m = { l: narrow ? 64 : 108, r: 12, t: 8, b: 26 };
  const d0 = day(c.domain[0]), d1 = day(c.domain[1]), cutoff = day(D.meta.through);
  const x = d3.scaleTime().domain([d0, d1]).range([m.l, W - m.r]);
  const rowH = 32, giftH = 58, payH = 50, n = c.awards.length;
  const yG = m.t, yA = yG + giftH, yP = yA + n * rowH + 10, H = yP + payH + m.b, yEnd = yP + payH;
  const svg = sv("svg", { viewBox: "0 0 " + W + " " + H, width: W, height: H, role: "group", "aria-label": "Timeline for " + c.title + ": gifts, awards and payments, 2021 to 2026" });
  if (cutoff < d1) {
    svg.append(sv("rect", { class: "tl-future", x: x(cutoff), y: m.t, width: x(d1) - x(cutoff), height: yEnd - m.t }));
    if (x(d1) - x(cutoff) > 64) svg.append(sv("text", { class: "tl-axis", x: x(cutoff) + 5, y: m.t + 11 }, "no data yet"));
  }
  d3.timeYear.range(d0, d1).forEach((yr) => {
    svg.append(sv("line", { class: "tl-grid", x1: x(yr), x2: x(yr), y1: m.t, y2: yEnd }));
    svg.append(sv("text", { class: "tl-axis", x: x(yr) + 4, y: H - 8 }, String(yr.getFullYear())));
  });
  svg.append(sv("line", { class: "tl-grid", x1: m.l, x2: W - m.r, y1: yEnd, y2: yEnd }));
  svg.append(sv("text", { class: "tl-lab", x: m.l - 8, y: yG + giftH / 2 + 5, "text-anchor": "end" }, "Gifts"));
  svg.append(sv("text", { class: "tl-lab", x: m.l - 8, y: yP + payH / 2 - 2, "text-anchor": "end" }, "Paid"));
  svg.append(sv("text", { class: "tl-lab2", x: m.l - 8, y: yP + payH / 2 + 11, "text-anchor": "end" }, "by month"));
  // award rows
  c.awards.forEach((a, i) => {
    const y = yA + i * rowH, mid = rowH / 2;
    const g = sv("g", { class: "tl-row", transform: "translate(0," + y + ")", tabindex: "0", role: "button", "aria-label": "Resolution " + a.res + ", " + fd(a.vote) + ", introduced by Commissioner " + a.sponsor + ", " + (a.amount == null ? "amount not stated" : "up to " + f0(a.amount)) + ". Open details." },
      sv("rect", { class: "tl-hit", x: 0, y: 0, width: W, height: rowH }));
    const bx0 = Math.max(d0, new Date(day(a.vote) - 365 * 86400000));
    g.append(sv("rect", { class: "tl-band", x: x(bx0), y: 4, width: Math.max(0, x(day(a.vote)) - x(bx0)), height: rowH - 8 }));
    if (a.start && a.end) {
      const x1 = x(Math.max(day(a.start), d0)), x2 = x(Math.min(day(a.end), d1));
      g.append(sv("rect", { class: "tl-term", x: x1, y: mid - 5, width: Math.max(3, x2 - x1), height: 10, rx: 4 }));
    }
    const vx = x(day(a.vote));
    g.append(sv("path", { class: "tl-vote", d: "M" + vx + "," + (mid - 7) + " l6,7 l-6,7 l-6,-7 z", stroke: "var(--surface)", "stroke-width": 1.5 }));
    g.append(sv("text", { class: "tl-lab", x: m.l - 8, y: mid - 1, "text-anchor": "end" }, (narrow ? "" : "R-") + a.res));
    g.append(sv("text", { class: "tl-lab2", x: m.l - 8, y: mid + 11, "text-anchor": "end" }, a.amount == null ? "not stated" : (narrow ? compact(a.amount) : f0(a.amount))));
    const open = () => openAward(c, a);
    g.addEventListener("click", open);
    g.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); } });
    tipOn(g, () => [h("b", null, "R-" + a.res), " · " + fd(a.vote), h("br"), "Introduced by " + a.sponsor, h("br"), a.amount == null ? "amount not stated" : "up to " + f0(a.amount) + (a.over ? " (over $17,500)" : " (at or under $17,500)"),
      h("br"), a.gifts_before.length + " gift(s) in the year before" + (a.start ? ", " + a.gifts_inside.length + " inside the term" : "")]);
    svg.append(g);
  });
  // gifts
  const groups = d3.rollups(c.gifts, (v) => v, (g) => g.date + "|" + g.to).map(([k, v]) => ({ date: v[0].date, to: v[0].to, items: v, total: d3.sum(v, (z) => z.amount) })).sort((a, b) => a.date.localeCompare(b.date));
  const cy = yG + giftH / 2 + 6;
  groups.forEach((gr, i) => {
    const cx = x(day(gr.date)), r = Math.min(11, Math.max(5.5, 4 + Math.sqrt(gr.total) / 6));
    svg.append(sv("line", { class: "tl-guide", x1: cx, x2: cx, y1: cy, y2: yA + n * rowH }));
    const near = i > 0 && cx - x(day(groups[i - 1].date)) < 70;
    const cnt = gr.items.length > 1 ? " ×" + gr.items.length : "";
    const lab = narrow ? f0(gr.total) + cnt : f0(gr.total) + cnt + " → " + gr.to;
    const anchor = cx > W - 90 ? "end" : cx < m.l + 30 ? "start" : "middle";
    const ly = near ? cy + r + 14 : cy - r - 7;
    const g = sv("g", { class: "tl-giftg", tabindex: "0", role: "button", "aria-label": f0(gr.total) + " in " + gr.items.length + " gift(s) to Commissioner " + gr.to + " on " + fd(gr.date) + ". Open details." },
      sv("circle", { class: "hit", cx, cy, r: 18 }), sv("circle", { class: "tl-gift", cx, cy, r }), sv("circle", { class: "ring", cx, cy, r: r + 3 }),
      sv("text", { class: "tl-giftlab", x: cx, y: ly, "text-anchor": anchor }, lab));
    const open = () => (gr.items.length === 1 ? openGift(gr.items[0], c) : showDrawer(f0(gr.total) + " to " + gr.to + ", " + fd(gr.date), [h("p", { class: "small" }, gr.items.length + " gifts on the same day. Pick one."),
      h("div", { style: "display:grid;gap:6px" }, gr.items.map((it) => h("button", { class: "btn", type: "button", on: { click: () => openGift(it, c) } }, f0(it.amount) + " · " + it.donor)))]));
    g.addEventListener("click", open);
    g.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); } });
    tipOn(g, () => [h("b", null, f0(gr.total)), " to Commissioner " + gr.to, h("br"), fd(gr.date) + " · " + gr.items.length + " gift(s)", h("br"), gr.items.map((z) => z.donor).join("; ")]);
    svg.append(g);
  });
  // payments
  const first = c.payments.length ? day(c.payments[0].m + "-01") : null;
  if (first) {
    const byM = new Map(c.payments.map((p) => [p.m, p.a]));
    const series = []; const endM = new Date(Math.min(day(c.payments[c.payments.length - 1].m + "-01"), cutoff));
    for (let t = new Date(first); t <= endM; t = new Date(t.getFullYear(), t.getMonth() + 1, 1)) {
      const key = t.getFullYear() + "-" + String(t.getMonth() + 1).padStart(2, "0");
      series.push({ t: new Date(t), key, a: byM.get(key) || 0 });
    }
    const ymax = d3.max(series, (d) => d.a) || 1, y = d3.scaleLinear().domain([0, ymax]).range([yEnd, yP + 6]);
    const area = d3.area().x((d) => x(d.t)).y0(yEnd).y1((d) => y(d.a)).curve(d3.curveStepAfter);
    const closed = series.concat([{ t: new Date(endM.getFullYear(), endM.getMonth() + 1, 1), a: 0 }]);
    svg.append(sv("path", { class: "tl-pay", d: area(closed) }));
    const peak = series.reduce((p, d) => (d.a > p.a ? d : p), series[0]);
    const px = x(peak.t);
    svg.append(sv("text", { class: "tl-axis halo", x: px > W - 110 ? px : px + 5, y: yP + 12, "text-anchor": px > W - 110 ? "end" : "start" }, "peak " + compact(peak.a) + " (" + fm(peak.key) + ")"));
    const overlay = sv("rect", { x: m.l, y: yP, width: W - m.r - m.l, height: payH, fill: "transparent" });
    overlay.addEventListener("pointermove", (e) => {
      const bb = svg.getBoundingClientRect(), sx = (e.clientX - bb.left) * (W / bb.width), t = x.invert(sx);
      const d = series.reduce((p, q) => (Math.abs(q.t - t) < Math.abs(p.t - t) ? q : p), series[0]);
      showTip(e.clientX, e.clientY, [h("b", null, f0(d.a)), " paid in " + fm(d.key)]);
    });
    overlay.addEventListener("pointerleave", hideTip);
    svg.append(overlay);
  } else {
    svg.append(sv("text", { class: "tl-axis", x: m.l + 6, y: yP + payH / 2 + 4 }, "no payments in the bill lists"));
  }
  host.append(svg);
}
function tlLegend() {
  const ico = (inner) => sv("svg", { viewBox: "0 0 22 14", "aria-hidden": "true" }, inner);
  return h("div", { class: "tl-legend" },
    h("span", null, ico(sv("circle", { cx: 11, cy: 7, r: 5.5, fill: "var(--orange)", stroke: "var(--surface)", "stroke-width": 2 })), "Gift to a commissioner’s committee"),
    h("span", null, ico(sv("rect", { x: 1, y: 3, width: 20, height: 8, rx: 4, fill: "var(--blue)" })), "Term of the award"),
    h("span", null, ico(sv("path", { d: "M11,1 l6,6 l-6,6 l-6,-6 z", fill: "var(--ink)" })), "The Board’s vote"),
    h("span", null, ico(sv("rect", { x: 1, y: 1, width: 20, height: 12, fill: "var(--band)" })), "The 12 months before the vote"),
    h("span", null, ico(sv("path", { d: "M1,13 V8 H6 V4 H11 V9 H16 V6 H21 V13 z", fill: "var(--blue)", "fill-opacity": ".25", stroke: "var(--blue)" })), "Township payments by month"));
}
const hosts = [];
function renderCases() {
  $("#base-rate").textContent = D.cards.base_rate;
  const root = $("#cases");
  D.cases.forEach((c) => {
    const card = D.cards.cards.find((k) => k.id === c.card);
    const tl = h("div", { class: "tl" });
    hosts.push([tl, c]);
    const facts = h("div", { class: "facts" },
      h("span", null, "Gifts since 2021: ", h("b", null, f0(c.gifts_total)), " (" + c.gifts.length + ")"), h("span", null, "Awards in the table: ", h("b", null, String(c.awards.length))),
      h("span", null, "Township paid: ", h("b", null, f0(c.paid_total)), " (" + fd(c.paid_first) + " to " + fd(c.paid_last) + ")"),
      c.statewide ? h("span", null, "Gave ", h("b", null, f0(c.statewide.dollars)), " in " + c.statewide.gifts + " gifts statewide since " + c.statewide.since) : null);
    const gt = c.gifts.map((g) => h("tr", null, h("td", null, fd(g.date)), h("td", { class: "n" }, f0(g.amount)), h("td", null, "Commissioner " + g.to), h("td", null, g.donor), h("td", null, h("a", { href: g.link, target: "_blank", rel: "noopener noreferrer" }, "ELEC ↗"))));
    const at = c.awards.map((a) => h("tr", null, h("td", null, "R-" + a.res), h("td", null, fd(a.vote)), h("td", null, a.sponsor), h("td", { class: "n" }, a.amount == null ? "not stated" : f0(a.amount)), h("td", null, a.start ? fd(a.start) + " to " + fd(a.end) : "not stated"),
      h("td", { class: "n" }, String(a.gifts_before.length)), h("td", { class: "n" }, a.start ? String(a.gifts_inside.length) : "–")));
    const art = h("article", { class: "case", id: "case-" + c.id },
      h("header", null, h("h3", null, c.title), h("div", { class: "meta" }, c.role + ". " + c.sponsors + "."), facts),
      tl, tlLegend(),
      c.earlier_note ? h("p", { class: "note" }, c.earlier_note) : null,
      h("p", { class: "note" }, "Tap a dot or a row for the record behind it."),
      h("details", { class: "tv" }, h("summary", null, "Show the timeline as tables"), h("div", { class: "tbl-wrap" }, h("table", null, h("thead", null, h("tr", null, ["Date", "Amount", "To", "Donor, as filed", "Record"].map((t, i) => h("th", { class: i === 1 ? "n" : "" }, t)))), h("tbody", null, gt))),
        h("div", { class: "tbl-wrap" }, h("table", null, h("thead", null, h("tr", null, ["Resolution", "Adopted", "By", "Ceiling", "Term", "Gifts, 12 months before", "Gifts in term"].map((t, i) => h("th", { class: i > 4 || i === 3 ? "n" : "" }, t)))), h("tbody", null, at)))));
    if (card) art.append(plainLine(card), pvCard(card, c));
    else art.append(h("p", { class: "note" }, "Not one of the 19 cards: every award here is at or under $15,000, below the $17,500 line the 2023 rule uses, so the rule does not apply by its terms. It is shown because the firm appears on both lists."));
    const first = !root.querySelector("details.case-d");
    const det = h("details", { class: "case-d", id: "cased-" + c.id, open: first },
      h("summary", null, h("span", { class: "cd-t" }, c.title), h("span", { class: "cd-n" }, "gifts " + f0(c.gifts_total) + " · " + c.awards.length + " awards · Township paid " + f0(c.paid_total))), art);
    det.addEventListener("toggle", () => { if (det.open) drawTimeline(tl, c); });
    root.append(det);
  });
}

/* ---------- plain-language layer: start here, tax bill, family, what you can do, words ---------- */
const evs = (refs) => (refs || []).map((r) => [evBtn(r), " "]);
/* the opening: the stance in one line and the five proofs as tiles, each linking to where its proof is shown */
function renderCase() {
  const P = D.proofs, host = $("#case-body");
  $("#h-case").textContent = P.title; $("#case-lede").textContent = P.lede;
  host.append(h("p", { class: "stance" }, P.stance),
    h("div", { class: "proof-tiles" }, P.tiles.map((t, i) => h("article", { class: "proof-tile" },
      h("span", { class: "pt-k" }, (i + 1) + " · " + t.k),
      h("span", { class: "pt-n" }, t.n),
      h("p", { class: "pt-t" }, gradeChip(t.grade), " ", t.text),
      h("span", { class: "pt-refs" }, evs(t.refs)),
      h("a", { class: "pt-go", href: "#" + t.href, on: { click: () => setTimeout(openFromHash, 0) } }, "See the record →")))),
    h("p", { class: "small", style: "margin-top:10px;max-width:78ch" }, P.not_saying));
}
function renderStart() {
  const P = D.plain.start;
  $("#h-start").textContent = P.title;
  const q = P.quote;
  $("#start-body").append(
    h("ol", { class: "start-list" }, P.items.map((i) => h("li", null, h("b", null, i.k + ". "), i.t, " ", evs(i.refs)))),
    h("blockquote", { class: "q start-q" }, "“…" + q.t + ".”", h("div", { class: "small" }, "— " + q.who + " ", evs(q.refs)), h("p", { class: "small", style: "margin:6px 0 0" }, q.after)),
    outlineBox(D.outline),
    h("div", { class: "chart-key", role: "note" }, h("b", null, "How to read the charts. "),
      "Each chart’s headline says what it shows. Where one bar or box is the point, it is ",
      h("span", { class: "ck ck-hot" }, "orange"), " and the rest are ", h("span", { class: "ck ck-ctx" }, "gray"), ", for scale. ",
      h("span", { class: "ck ck-twp" }, "Blue"), " is money or action of the Township itself. Every chart opens as a table, and every number links to its record."));
}
function outlineBox(O) {
  const go = (id) => (e) => { const el = document.getElementById(id); if (el && el.tagName === "DETAILS") el.open = true; };
  const mark = (s) => s.grade ? h("span", { class: "ol-g" }, gradeChip(s.grade)) : h("span", { class: "ol-m" }, ["shown", "reading", "missing"].map((k) => s[k] ? h("span", { class: "t-chip" }, h("span", { class: "t-mark t-" + k, "aria-hidden": "true" }, MARK[k]), " " + s[k], h("span", { class: "sr" }, " " + k)) : null));
  return h("details", { class: "outline", id: "outline" }, h("summary", null, O.title),
    h("p", { class: "small" }, O.intro),
    h("ol", { class: "ol-list" }, O.areas.map((a) => h("li", null,
      h("a", { href: "#" + a.anchor, on: { click: go(a.anchor) } }, a.name), mark(a.strength), h("span", { class: "ol-t" }, a.text, " ", evs(a.refs))))),
    h("p", { class: "small" }, O.not_found));
}
function renderGuide() {
  const g = D.plain.timeline_guide;
  $("#tl-guide-h").textContent = g.title;
  $("#tl-guide-list").append(...g.steps.map((s) => h("li", null, s)));
}
function barRows(rows, max) {
  return h("div", { class: "bars cmp" }, rows.map((r) => h(r.on ? "button" : "div", { class: "bar-row" + (r.on ? " click" : ""), type: r.on ? "button" : null, on: r.on ? { click: r.on } : null },
    h("span", null, r.label), h("div", { class: "track" }, h("div", { class: "fill" + (r.hot ? " hot" : ""), style: "width:" + (100 * r.value / max) + "%" })), h("span", { class: "val" }, r.text))));
}
function renderBill() {
  const B = D.household, host = $("#bill-body");
  $("#bill-lede").textContent = "The Township’s own 2026 budget presentation builds its examples on an average assessed home of " + f0(B.assessed) + ". The combined 2026 rate is $" + B.rate.toFixed(3) + " for every $100 of assessed value.";
  const col = { school: ["var(--seg-dark)", "var(--on-seg-dark)"], muni: ["var(--blue)", "var(--on-blue)"], county: ["var(--seg-mid)", "var(--ink)"], library: ["var(--aqua)", "var(--ink)"] };
  const bar = h("div", { class: "per100", role: "img", "aria-label": "The average 2026 bill of " + f0(B.total) + ": " + B.parts.map((p) => f0(p.amount) + " " + p.label).join("; ") },
    B.parts.map((p) => h("div", { class: "seg", style: "flex:" + p.amount + " 1 0;background:" + col[p.id][0] + ";color:" + col[p.id][1] }, 100 * p.amount / B.total > 8 ? f0(p.amount) : "")));
  const key = h("div", { class: "key" }, B.parts.map((p) => h("div", null, h("span", { class: "sw", style: "background:" + col[p.id][0] }),
    h("span", { style: "min-width:0" }, h("b", null, f0(p.amount) + " "), p.label + " · " + p.who + " · up " + f0(p.change) + " from 2025 ", evBtn(p.ref)))));
  host.append(h("h3", null, "The average home’s 2026 bill: " + f0(B.total)), bar, key,
    h("p", { class: "small", style: "margin-top:10px" }, "Up " + f0(B.total_change) + " from 2025, about $" + B.per_month_change + " a month. The Township has no say over the school, county and library parts: its own deck says each is “set independently.” ", evBtn("RF06"), " ", evBtn("RF09"), " ", grades([["A", "Township budget presentation"]])));
  // where the town's part goes
  const top = B.muni_lines[0].dollars;
  host.append(h("h3", { style: "margin-top:30px" }, "Where the town’s " + f0(B.muni_total) + " goes"),
    h("p", { class: "small" }, "The deck says all people costs (salary, health, pension) are included in each area. ", evBtn("RF10"), " ", evBtn("RF11")),
    barRows(B.muni_lines.map((l, i) => ({ label: l.label, value: l.dollars, hot: i === 0, text: f0(l.dollars) + " · " + l.pct.toFixed(1) + "%" })), top));
  // rule of thumb with a small calculator
  const out = h("output", { "aria-live": "polite" });
  const inp = h("input", { type: "text", inputmode: "numeric", value: "1,000,000", "aria-label": "A dollar amount raised in property tax" });
  const show = () => { const v = parseFloat(inp.value.replace(/[^0-9.]/g, "")) || 0; out.textContent = "If the town raised " + f0(v) + " in property tax in one year, the average home would pay about " + f0(v * B.per_million / 1e6) + " of it that year."; };
  inp.addEventListener("input", show);
  const chip = (t, v) => h("button", { class: "btn chipf", type: "button", "aria-pressed": "false", on: { click: () => { inp.value = v.toLocaleString("en-US"); show(); } } }, t);
  host.append(h("div", { class: "callout rot" }, h("b", null, "A rule of thumb you can try"),
    h("p", { style: "margin:0 0 8px" }, "Every $1 million the town raises in property tax adds about $" + Math.round(B.per_million) + " a year to the average home’s bill. ", grades([["C", "My arithmetic from the deck"]])),
    h("div", { class: "calc" }, h("label", null, "Try an amount: ", inp), out),
    h("div", { class: "xp-bar", style: "margin:8px 0 0" }, chip("$87,000 · the new “government relations” renewal", 87000), chip("$359,000 · total paid to that firm since 2022, over several years", 359000), chip("$3,147,989 · this year’s increase in the town levy (the deck says the bill rose $324)", 3147989)),
    h("p", { class: "small", style: "margin:8px 0 0" }, "How: the average assessed value (" + f0(B.assessed) + ") divided by the town’s total taxable value (" + compactB(B.valuation) + "), times $1 million. The State requires a cushion for unpaid taxes, so the true figure is a little higher. ", evBtn("RF17"))));
  show();
  // the Township's own five-town comparison
  const mx = Math.max(...B.peers.map((p) => p.bill));
  host.append(h("h3", { style: "margin-top:30px" }, "How the bill compares with four nearby towns"),
    h("p", { class: "small" }, "This is the Township’s own table of 2025 average bills. The Township chose the four towns, and says Belleville and Bloomfield are lower while West Orange and Montclair are higher. Bills depend on home values and State aid as well as on how a town spends. Tap a row. ", evBtn(B.peer_ref), " ", grades([["A", "Township budget presentation"]])),
    barRows(B.peers.map((p) => ({ label: p.name, value: p.bill, hot: p.name === "Nutley", text: f0(p.bill), on: () => showDrawer(p.name, [kv([["Average 2025 tax bill", f0(p.bill)], ["Average assessed home", f0(p.home)], ["Median household income", f0(p.income)], ["Population", p.pop.toLocaleString("en-US")], ["School aid per resident", f0(p.aid)]]),
      h("p", { class: "small" }, "From the Township’s 2026 budget presentation, which says it chose towns with similar incomes, home values and populations, and that Nutley gets less school aid per resident than Belleville or Bloomfield."), h("p", null, evBtn("RF20"), " ", evBtn("RF23"), " ", evBtn("RF24"))]) })), mx));
}
const compactB = (v) => "$" + (v / 1e9).toFixed(2) + " billion";
function famBlock(b, i) {
  return h("details", { class: "fam-block", id: "fam-" + b.id, open: innerWidth >= 760 && i === 0 },
    h("summary", null, h("h3", null, b.title), h("span", { class: "tag" }, b.dept), h("span", { class: "small muted" }, b.facts.length + (b.facts.length === 1 ? " record" : " records"))),
    h("ul", { class: "facts" }, b.facts.map((f) => h("li", null, gradeChip(f.grade), h("span", null, f.text + " ", evs(f.refs))))),
    h("p", { class: "ns" }, h("b", null, "Not shown: "), b.not_shown), h("p", { class: "st" }, h("b", null, "What would settle it: "), b.settle));
}
function renderFamily() {
  const Fm = D.family, host = $("#family-body"), d = Fm.definitions;
  $("#family-lede").textContent = Fm.lede;
  host.append(h("div", { class: "fam-def" }, h("h3", null, d.title),
    h("div", { class: "two-col" },
      h("div", { class: "panel" }, h("div", { class: "lab" }, d.state.label), h("p", { style: "margin:0 0 6px" }, d.state.text), evs(d.state.refs)),
      h("div", { class: "panel" }, h("div", { class: "lab" }, d.town.label), h("p", { style: "margin:0 0 6px" }, d.town.text), evs(d.town.refs))),
    h("p", { style: "margin-top:12px" }, d.so_what),
    h("div", { class: "mynote2" }, h("b", null, d.example_title), h("p", { style: "margin:4px 0 6px" }, d.example), evs(d.example_refs))));
  host.append(h("div", { class: "fam-blocks" }, Fm.blocks.map(famBlock)));
  host.append(h("div", { class: "panel fam-others" }, h("h3", null, Fm.others.title), h("p", null, Fm.others.text), h("p", null, Fm.others.more), h("p", { class: "small", style: "margin:0" }, Fm.others.checked)));
  renderChartCheck(Fm.chart, host);
}
/* the "18 families" chart, checked: one bar of the verdict counts, then what holds and what does not */
function renderChartCheck(C, host) {
  const n = C.counts;
  const seg = [["holds", "var(--blue)", "var(--on-blue)"], ["part", "var(--aqua)", "var(--ink)"], ["fails", "var(--orange)", "var(--on-orange)"], ["open", "var(--seg-mid)", "var(--ink)"]];
  const bar = h("div", { class: "per100", role: "img", "aria-label": C.bar_label + ": " + seg.map(([k]) => n[k] + " " + C.keys[k][0].toLowerCase()).join("; ") },
    seg.map(([k, bg, fg]) => h("div", { class: "seg", style: "flex:" + n[k] + " 1 0;background:" + bg + ";color:" + fg }, 100 * n[k] / n.total > 7 ? String(n[k]) : "")));
  const key = h("div", { class: "key" }, seg.map(([k, bg]) => h("div", null, h("span", { class: "sw", style: "background:" + bg }),
    h("span", { style: "min-width:0" }, h("b", null, n[k] + " " + C.keys[k][0] + ". "), C.keys[k][1]))));
  const list = (items) => h("ul", { class: "facts" }, items.map((f) => h("li", null, gradeChip(f.grade), h("span", null, f.text + " ", evs(f.refs)))));
  host.append(h("div", { class: "panel fam-chart", id: "fam-chart" }, h("h3", null, C.title), h("p", null, C.intro), h("div", { class: "lab", style: "margin-top:14px" }, C.bar_label), bar, key,
    h("div", { class: "two-col chart-cols" },
      h("div", null, h("h4", null, C.holds_title), list(C.holds)),
      h("div", null, h("h4", null, C.fails_title), h("p", { class: "small", style: "margin:0 0 8px" }, C.fails_note), list(C.fails))),
    h("div", { class: "mynote2" }, h("b", null, C.main.title), h("p", { style: "margin:4px 0 6px" }, C.main.text), evs(C.main.refs))));
}
function renderOneNutley() {
  const O = D.one_nutley;
  $("#h-on").textContent = O.title; $("#on-lede").textContent = O.lede;
  $("#on-body").append(h("div", { class: "mynote2" }, h("b", null, "In short"), h("p", { style: "margin:4px 0 0" }, O.short)),
    h("div", { class: "fam-blocks" }, O.blocks.map(famBlock)));
}
/* ---------- department by department ---------- */
function openDept(id) { const d = document.getElementById("dept-" + id); if (d && d.tagName === "DETAILS") d.open = true; }
function deptCard(c, i) {
  const inactive = c.parts.some((p) => p.inactive);
  return h("details", { class: "fam-block dept", id: "dept-" + c.id, open: false },
    h("summary", null, h("h3", null, c.title), h("span", { class: "tag" }, c.who),
      c.budget ? h("span", { class: "small muted" }, f0(c.budget) + " in " + c.lines + (c.lines === 1 ? " budget line" : " budget lines")) : null),
    h("p", { class: "dept-plain" }, c.plain, " ", evs(c.plain_refs)),
    h("ul", { class: "facts" }, c.facts.map((f) => h("li", null, gradeChip(f.grade), h("span", null, f.text + " ", evs(f.refs))))),
    h("p", { class: "ns" }, h("b", null, "Not shown yet: "), c.not_shown),
    h("p", { class: "ask" }, h("b", null, "Ask: "), "“" + c.ask + "”"),
    h("p", { class: "st" }, h("b", null, "What would settle it: "), c.settle),
    h("div", { class: "parts" },
      h("div", { class: "lab" }, "Every part (" + c.parts.length + ")"),
      h("ul", { class: "part-list" }, c.parts.map((p) => h("li", { class: p.inactive ? "inactive" : null }, p.name, p.budget ? h("span", { class: "amt" }, f0(p.budget)) : null))),
      h("p", { class: "small muted", style: "margin:8px 0 0" }, "This page’s research has read " + c.read + " of these " + c.total + " parts closely." +
        (inactive ? " Grey italics: listed in the 2024 assignments, with no activity found since." : ""))));
}
function renderDepartments() {
  const P = D.departments, host = $("#dept-body");
  $("#h-dept").textContent = P.title; $("#dept-lede").textContent = P.lede;
  host.append(h("h3", null, P.who_title),
    h("ul", { class: "who-grid" }, P.who.map((w) => h("li", { class: "who-tile" },
      h("a", { href: "#dept-" + w.to, on: { click: () => openDept(w.to) } }, w.k),
      h("p", null, w.t, " ", evs(w.refs))))),
    h("p", { class: "small", style: "margin-top:10px" }, P.money_note),
    h("div", { class: "fam-blocks" }, P.cards.map(deptCard)));
}

/* ---------- what the Township posts ---------- */
/* ---------- what residents raise (public comment) and one issue followed through the record ---------- */
const NOT_IN_ADDRESS = new Set(["Flooding and stormwater", "Records, minutes and transparency"]);
const TOPIC_SHORT = { "Parks, fields and trees": "parks and trees", "Police, fire and safety": "public safety", "Development and redevelopment": "development", "Traffic, parking and speeding": "traffic and parking", "Records, minutes and transparency": "public records", "Taxes and the budget": "taxes", "Schools and the Board of Education": "schools", "Flooding and stormwater": "flooding", "Contracts, bills and lawyers' fees": "contracts and bills" };
function renderResidents() {
  const R = D.residents, host = $("#res-body");
  $("#h-res").textContent = R.title; $("#res-lede").textContent = R.lede;
  const T = R.topics.filter((t) => t.speakers > 0), max = Math.max(...T.map((t) => t.speakers));
  const top = T.slice(0, 4).map((t) => TOPIC_SHORT[t.topic] || t.topic.toLowerCase()), gap = T.filter((t) => NOT_IN_ADDRESS.has(t.topic)).map((t) => TOPIC_SHORT[t.topic]);
  host.append(h("figure", { class: "t-fig res-fig" },
    h("h4", null, "Residents most often raise " + top.slice(0, 3).join(", ") + " and " + top[3] + "; " + gap.join(" and ") + " are missing from the Mayor's 2026 address"),
    h("p", { class: "fig-sub" }, R.chart_sub),
    figKey([["k-gap", "Raised by residents, not mentioned in the June 2026 State of the Township address"], ["k-ctx", "Other topics"]]),
    h("div", { class: "bars ladder res-bars", role: "img", "aria-label": T.map((t) => t.topic + ": " + t.speakers + " speakers").join("; ") },
      T.map((t) => { const subs = R.subtopics.filter((x) => x.topic === t.topic);
        return srcMark(h("div", { class: "bar-row" }, h("span", null, t.topic),
          h("div", { class: "track" }, h("div", { class: "fill " + (NOT_IN_ADDRESS.has(t.topic) ? "k-gap" : "k-ctx"), style: "width:" + (100 * t.speakers / max) + "%" })),
          h("span", { class: "val" }, t.speakers + (t.speakers === 1 ? " speaker" : " speakers"))),
          t.topic + ": " + t.speakers + " speakers at " + t.meetings + " meetings", R.chart_refs,
          [["First posted meeting where a resident raised it (" + fd(t.first) + ")", t.first_url], ...subs.filter((x) => x.example).map((x) => ["First meeting for “" + x.subtopic + "” (" + fd(x.first) + ")", x.example])],
          [h("p", null, t.speakers + " different speakers raised this at " + t.meetings + " posted meetings; the most active speaker at " + t.busiest + " of them."),
           subs.length ? h("ul", null, subs.map((x) => h("li", null, x.subtopic + ": " + x.speakers + " speakers, " + x.meetings + " meetings"))) : null]); })),
    h("figcaption", { class: "small" }, R.chart_note, " ", evs(R.chart_refs), " ", evs(["RC09"])),
    h("details", { class: "tv" }, h("summary", null, "Show as a table"),
      h("div", { class: "tbl-wrap" }, h("table", null, h("thead", null, h("tr", null, h("th", null, "Topic"), h("th", { class: "n" }, "Speakers"), h("th", { class: "n" }, "Meetings"), h("th", { class: "n" }, "Meetings by the most active speaker"), h("th", { class: "n" }, "Times raised"))),
        h("tbody", null, T.map((t) => h("tr", null, h("td", null, t.topic), h("td", { class: "n" }, String(t.speakers)), h("td", { class: "n" }, String(t.meetings)), h("td", { class: "n" }, String(t.busiest)), h("td", { class: "n" }, String(t.turns))))))))),
    h("details", { class: "res-before" }, h("summary", null, "What residents ask within the five broadest topics"),
      h("div", { class: "tbl-wrap" }, h("table", null, h("thead", null, h("tr", null, h("th", null, "Topic"), h("th", null, "Sub-theme"), h("th", { class: "n" }, "Speakers"), h("th", { class: "n" }, "Meetings"))),
        h("tbody", null, R.subtopics.map((s) => h("tr", null, h("td", null, TOPIC_SHORT[s.topic] || s.topic), h("td", null, s.subtopic), h("td", { class: "n" }, String(s.speakers)), h("td", { class: "n" }, String(s.meetings)))))))),
    h("h3", null, R.concerns_title),
    h("ul", { class: "res-concerns" }, R.concerns.map((c) => h("li", null, h("b", null, c.ask), h("p", null, gradeChip(c.grade), " ", c.text, " ", evs(c.refs))))),
    h("h3", { id: "kingsland" }, R.case_title), on3Timeline(R.on3_tl),
    h("details", { class: "res-before" }, h("summary", null, R.case_before_title + " (" + R.case_before.length + " records)"),
      h("ol", { class: "res-case" }, R.case_before.map((f) => h("li", null, gradeChip(f.grade), " ", f.text, " ", evs(f.refs))))),
    h("ol", { class: "res-case" }, R.case.map((f) => h("li", null, gradeChip(f.grade), " ", f.text, " ", evs(f.refs)))),
    h("p", { class: "small" }, h("b", null, "Not shown: "), R.case_not_shown, " ", evs(R.case_not_shown_refs)),
    h("p", { class: "small" }, h("b", null, "What would settle it: "), R.case_ask),
    // what the Board changed in the law for the data-center site: the old zone against the new plan, row by row
    h("h3", { id: "dc-law" }, R.dc_law_title), h("p", { class: "takeaway" }, R.dc_law_lede),
    h("div", { class: "tbl-wrap" }, h("table", { class: "dc-law" },
      h("caption", { class: "sr" }, R.dc_law_title),
      h("thead", null, h("tr", null, h("th", { scope: "col" }, "What"), h("th", { scope: "col" }, "Old M-O zone"), h("th", { scope: "col" }, "Kingsland plan (Ord. 3589)"), h("th", { scope: "col" }, "Records"))),
      h("tbody", null, R.dc_law_rows.map((r) => h("tr", null, h("th", { scope: "row" }, r.what), h("td", null, r.before), h("td", null, r.after), h("td", { class: "nw" }, gradeChip(r.grade), " ", evs(r.refs))))))),
    h("p", { class: "hint" }, "Swipe the table sideways on a phone."),
    h("h4", null, R.dc_open_title),
    h("ul", { class: "res-case" }, R.dc_open.map((f) => h("li", null, gradeChip(f.grade), " ", f.text, " ", evs(f.refs)))),
    // the land under the plan: who owns it, what it was, what it pays, and what other towns did
    h("h3", { id: "kingsland-site" }, R.site.title), h("p", { class: "takeaway" }, R.site.lede, " ", evs(R.site.lede_refs)),
    siteCompare(R.site.cmp),
    h("ul", { class: "res-case" }, R.site.facts.map((f) => h("li", null, gradeChip(f.grade), " ", f.text, " ", evs(f.refs)))),
    h("h3", null, R.adv.title), advChart(R.adv),
    h("ul", { class: "res-case" }, R.adv.more.map((f) => h("li", null, gradeChip(f.grade), " ", f.text, " ", evs(f.refs)))),
    h("h3", null, R.flood.title), floodStrip(R.flood),
    h("ul", { class: "res-case" }, R.flood.more.map((f) => h("li", null, gradeChip(f.grade), " ", f.text, " ", evs(f.refs)))),
    h("p", { class: "small" }, h("b", null, "What would settle it: "), R.flood.ask),
    h("h3", null, R.other_title),
    h("ul", { class: "res-case" }, R.other.map((f) => h("li", null, gradeChip(f.grade), " ", f.text, " ", evs(f.refs)))));
}
/* two lots of about 11 acres in the M-O zone: assessed value and the prior year's tax, each bar opens its records */
function siteCompare(C) {
  const usd = (v) => "$" + Math.round(v).toLocaleString("en-US");
  const measures = [["Assessed value, 2026", "value"], ["Prior year's tax, on the 2026 list", "tax"]];
  const group = ([label, k]) => {
    const max = Math.max(...C.rows.map((r) => r[k]));
    return h("div", { class: "sc-group" }, h("h5", null, label),
      h("div", { class: "bars sc-bars" }, C.rows.map((r) => srcMark(h("div", { class: "bar-row sc-" + r.key },
        h("span", null, r.label + " · " + r.acres + " acres"),
        h("div", { class: "track" }, h("div", { class: "fill", style: "width:" + (100 * r[k] / max).toFixed(1) + "%" })),
        h("span", { class: "val" }, usd(r[k]))), r.label + ": " + label + ", " + usd(r[k]), r.refs))));
  };
  return h("figure", { class: "site-cmp" },
    h("figcaption", null, h("b", null, C.title), h("span", { class: "small" }, C.sub)),
    ...measures.map(group),
    h("p", { class: "small" }, C.note, " ", evs(C.note_refs)),
    h("details", { class: "tv" }, h("summary", null, "Show as a table"),
      h("div", { class: "tbl-wrap" }, h("table", null,
        h("thead", null, h("tr", null, h("th", { scope: "col" }, "Lot"), h("th", { scope: "col", class: "n" }, "Acres"), h("th", { scope: "col", class: "n" }, "Assessed, 2026"), h("th", { scope: "col", class: "n" }, "Prior year's tax"), h("th", { scope: "col" }, "Records"))),
        h("tbody", null, C.rows.map((r) => h("tr", null, h("td", null, r.label), h("td", { class: "n" }, String(r.acres)), h("td", { class: "n" }, usd(r.value)), h("td", { class: "n" }, usd(r.tax)), h("td", null, evs(r.refs)))))))));
}
/* ON3 in time: earlier steps on a line (numbered), the six weeks drawn large; every step opens its records */
function on3Timeline(T) {
  const t = (d) => Date.parse(d + "T12:00:00Z"), [a, b] = T.domain.map(t), x = (d) => (100 * (t(d) - a) / (b - a)).toFixed(2) + "%";
  const years = []; for (let y = +T.domain[0].slice(0, 4); y < +T.domain[1].slice(0, 4); y++) years.push(y);
  return h("figure", { class: "t-fig o3-fig" },
    h("h4", null, T.head), h("p", { class: "fig-sub" }, T.sub),
    figKey([["k-said", "Earlier steps, 2021 to 2025"], ["k-gap", "The six weeks: votes"], ["k-twp", "Township money paid to the developer"]]),
    h("div", { class: "ftl", role: "img", "aria-label": T.early.map((e, i) => (i + 1) + ", " + fd(e.date)).join("; ") + "; the six weeks from " + fd(T.six[0]) + " to " + fd(T.six[1]) + "." },
      h("div", { class: "ftl-in" },
        h("div", { class: "ftl-band o3-six", style: "left:" + x(T.six[0]) + ";width:calc(" + x(T.six[1]) + " - " + x(T.six[0]) + ")" }),
        h("span", { class: "o3-six-lab", style: "left:" + x(T.six[0]) }, "6 weeks"),
        h("div", { class: "ftl-line" }),
        years.map((y) => h("span", { class: "ftl-yr", style: "left:" + x(y + "-01-01") }, String(y))),
        T.early.map((e, i) => { const m = h("span", { class: "ftl-m k-said" + (i % 2 ? " lo" : ""), style: "left:" + x(e.date) }, String(i + 1));
          tipOn(m, () => [h("b", null, fd(e.date) + "."), " ", e.text]); return srcMark(m, fd(e.date) + ": " + e.text, e.refs); }))),
    h("div", { class: "o3-zoom" }, h("div", { class: "o3-zoom-h" }, fd(T.six[0]).replace(/, \d{4}$/, "") + " to " + fd(T.six[1]), h("span", null, T.days.length + " meetings")),
      h("div", { class: "o3-days" }, T.days.map((d) => srcMark(h("div", { class: "o3-day" + (d.money ? " money" : "") },
        h("div", { class: "o3-dt" }, fd(d.date).replace(/, \d{4}$/, "")), h("ul", null, d.items.map((it) => h("li", null, it))),
        h("span", { class: "o3-tally" }, d.tally), " ", gradeChip(d.grade)), fd(d.date) + ": " + d.items.join(" "), d.refs)))),
    h("ol", { class: "tl-events" }, T.early.map((e) => h("li", null, h("b", null, fd(e.date) + ". "), gradeChip(e.grade), " ", e.text, " ", evs(e.refs)))));
}
/* ON3 advisers: payments by year, the government-relations retainer in orange, the traffic and planning advisers in gray */
function advChart(A) {
  const tot = A.years.map((_, i) => A.firms.reduce((t, f) => t + f.cents[i], 0)), max = Math.max(...tot);
  const usd = (c) => "$" + Math.round(c / 100).toLocaleString("en-US"), short = (n) => n.replace(/ \(.*/, "");
  const focus = A.firms.find((f) => f.focus), rest = A.firms.filter((f) => !f.focus);
  return h("figure", { class: "t-fig adv-fig" },
    h("h4", null, A.head),
    h("p", { class: "fig-sub" }, A.sub),
    figKey([["k-gap", focus.name], ["k-ctx", "Traffic and planning advisers (" + rest.map((f) => short(f.name)).join(", ") + ")"]]),
    h("div", { class: "bars ladder adv-bars", role: "img", "aria-label": A.years.map((y, i) => y + ": " + usd(tot[i]) + ", of which " + short(focus.name) + " " + usd(focus.cents[i])).join("; ") },
      A.years.map((y, i) => {
        const row = h("div", { class: "bar-row", tabindex: "0" }, h("span", null, y),
          h("div", { class: "track" }, A.firms.filter((f) => f.cents[i]).map((f) => h("div", { class: "seg " + (f.focus ? "k-gap" : "k-ctx"), style: "width:" + (100 * f.cents[i] / max) + "%" }))),
          h("span", { class: "val" }, usd(tot[i])));
        tipOn(row, () => [h("b", null, y + ": " + usd(tot[i])), A.firms.filter((f) => f.cents[i]).map((f) => [h("br"), short(f.name) + ": " + usd(f.cents[i])])]);
        srcMark(row, y + ": " + usd(tot[i]) + " to the four advisers", A.refs,
          A.firms.flatMap((f) => f.lines.filter((l) => l.date.startsWith(y)).map((l) => [short(f.name) + ", " + fd(l.date) + ", " + usd(l.cents), l.url])));
        return row;
      })),
    h("div", { class: "adv-split" }, h("p", { class: "bench-lab" }, A.split.text, " ", evs(A.split.refs)),
      h("div", { class: "split-row", role: "img", "aria-label": A.split.depts.map((d) => d + " $" + A.split.per.toLocaleString("en-US")).join("; ") },
        A.split.depts.map((d) => h("div", { class: "split-cell" }, h("span", { class: "split-d" }, d), h("span", { class: "split-v" }, "$" + A.split.per.toLocaleString("en-US")))))),
    h("figcaption", { class: "small" }, A.note, " Click a year for every payment and its bill list. ", evs(A.refs)),
    h("details", { class: "tv" }, h("summary", null, "Show as a table"),
      h("div", { class: "tbl-wrap" }, h("table", null,
        h("thead", null, h("tr", null, h("th", null, "Adviser"), A.years.map((y) => h("th", { class: "n" }, y)), h("th", { class: "n" }, "Total"))),
        h("tbody", null, A.firms.map((f) => h("tr", null, h("td", null, f.name), f.cents.map((c) => h("td", { class: "n" }, c ? usd(c) : "–")), h("td", { class: "n" }, usd(f.cents.reduce((x, c) => x + c, 0)))))),
          h("tr", null, h("th", null, "All four"), tot.map((c) => h("td", { class: "n" }, usd(c))), h("td", { class: "n" }, h("b", null, usd(tot.reduce((x, c) => x + c, 0)))))))));
}
/* the flood study in time: numbered events on one line, the span after the promised date shaded */
function floodStrip(F) {
  const t = (d) => Date.parse(d + "T12:00:00Z"), [a, b] = F.domain.map(t), x = (d) => (100 * (t(d) - a) / (b - a)).toFixed(2) + "%";
  const due = new Date(t(F.promised)); due.setUTCMonth(due.getUTCMonth() + 1);
  const end = F.events[F.events.length - 1].date, years = [];
  for (let y = +F.domain[0].slice(0, 4); y <= +F.domain[1].slice(0, 4); y++) years.push(y);
  const KIND = { twp: "Township decision", said: "What the Board said when residents asked", gap: "Today: no final report posted" };
  const fmt = (d) => new Date(t(d)).toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric", timeZone: "UTC" });
  return h("figure", { class: "t-fig flood-fig", id: "flood" },
    h("h4", null, F.head),
    h("p", { class: "fig-sub" }, F.sub),
    figKey([["k-twp", KIND.twp], ["k-said", KIND.said], ["k-gap", KIND.gap], ["k-band", F.band_label]]),
    h("div", { class: "ftl", role: "img", "aria-label": F.events.map((e, i) => (i + 1) + ", " + fmt(e.date) + ": " + KIND[e.kind]).join("; ") + ". Shaded from " + fmt(due.toISOString().slice(0, 10)) + ": " + F.band_label + "." },
      h("div", { class: "ftl-in" },
        h("div", { class: "ftl-band", style: "left:" + x(due.toISOString().slice(0, 10)) + ";right:calc(100% - " + x(end) + ")" }, h("span", null, F.band_label)),
        h("div", { class: "ftl-line" }),
        years.map((y) => h("span", { class: "ftl-yr", style: "left:" + x(y + "-01-01") }, String(y))),
        F.events.map((e, i) => {
          const m = h("span", { class: "ftl-m k-" + e.kind + (i % 2 ? " lo" : ""), style: "left:" + x(e.date), tabindex: "0" }, String(i + 1));
          tipOn(m, () => [h("b", null, fmt(e.date) + "."), " ", e.text]);
          srcMark(m, fmt(e.date) + ": " + e.text, e.refs);
          return m;
        }))),
    (() => { let run = 0; const total = F.paid.reduce((s, p) => s + p.cents, 0);
      return h("div", { class: "ftl-pay" },
        h("p", { class: "bench-lab" }, "Not yet confirmed: payments on the one Pennoni purchase order whose total matches the study, " + F.paid.length + " payments, $" + (total / 100).toLocaleString("en-US", { minimumFractionDigits: 2 }) + " by " + fmt(F.paid[F.paid.length - 1].date) + ". The bill lists do not say what the order was for; our match rests on the firm, the department and the amount, and records request P10 would settle it. Each mark is one payment; click a mark for its bill list. ", evs(["RC27"])),
        h("div", { class: "ftl-pay-in", role: "img", "aria-label": "Payments: " + F.paid.map((p) => fmt(p.date) + " $" + (p.cents / 100).toLocaleString("en-US")).join("; ") },
          h("div", { class: "ftl-pay-line" }),
          F.paid.map((p) => { run += p.cents; const pctDone = Math.round(100 * run / total);
            const mk = h("span", { class: "ftl-p", style: "left:" + x(p.date) + ";height:" + (6 + 0.18 * pctDone) + "px" });
            tipOn(mk, () => [h("b", null, fmt(p.date)), ": $" + (p.cents / 100).toLocaleString("en-US") + "; " + pctDone + "% of the contract paid"]);
            return srcMark(mk, "Payment of $" + (p.cents / 100).toLocaleString("en-US") + " on " + fmt(p.date) + " (" + pctDone + "% paid)", ["RC27"], [["Bill list, " + fmt(p.date), p.url]]); }))); })(),
    h("ol", { class: "tl-events" }, F.events.map((e) => h("li", null, h("b", null, fmt(e.date) + ". "), gradeChip(e.grade), " ", e.text, " ", evs(e.refs)))));
}
/* neighboring towns: share of governing-body meetings with posted minutes, 2024 and the five years together; Nutley in orange */
function benchFig(B) {
  const pct = (c) => Math.round(100 * c[0] / c[1]), y0 = B.years[0], y1 = B.years[B.years.length - 1];
  const N = B.rows.find((r) => r.town === "Nutley"), others = B.rows.filter((r) => r.town !== "Nutley");
  const block = (label, key) => h("div", { class: "bench-block" }, h("p", { class: "bench-lab" }, label),
    h("div", { class: "bars ladder res-bars", role: "img", "aria-label": label + ": " + B.rows.map((r) => r.town + " " + r[key][0] + " of " + r[key][1]).join("; ") },
      B.rows.map((r) => srcMark(h("div", { class: "bar-row" }, h("span", null, r.town),
        h("div", { class: "track" }, h("div", { class: "fill " + (r.town === "Nutley" ? "k-gap" : "k-ctx"), style: "width:" + pct(r[key]) + "%" })),
        h("span", { class: "val" }, r[key][0] + " of " + r[key][1])),
        r.town + ", " + label + ": minutes posted for " + r[key][0] + " of " + r[key][1] + " meetings", r.town === "Nutley" ? ["AR01", ...B.refs] : B.refs, [[r.town + "'s own meeting listing", r.url]]))));
  return h("figure", { class: "t-fig bench-fig" },
    h("h4", null, "In 2024 Nutley's Board posted minutes for " + N.y2024[0] + " of " + N.y2024[1] + " meetings; " + others.map((r) => r.town + " posted " + r.y2024[0] + " of " + r.y2024[1]).join(" and ")),
    h("p", { class: "fig-sub" }, B.title + " Governing-body meetings with minutes posted on each town's own website."),
    figKey([["k-gap", "Nutley Board of Commissioners"], ["k-ctx", "Belleville Town Council and Lyndhurst Board of Commissioners"]]),
    block("2024", "y2024"), block(y0 + " to " + y1 + " together", "all"),
    h("details", { class: "tv" }, h("summary", null, "Show as a table"),
      h("div", { class: "tbl-wrap" }, h("table", null, h("thead", null, h("tr", null, h("th", null, "Town"), h("th", { class: "n" }, "2024"), h("th", { class: "n" }, y0 + " to " + y1), h("th", null, "Listing"))),
        h("tbody", null, B.rows.map((r) => h("tr", null, h("td", null, r.town), h("td", { class: "n" }, r.y2024[0] + " of " + r.y2024[1]), h("td", { class: "n" }, r.all[0] + " of " + r.all[1]), h("td", null, extLink(r.url, "open"))))))) ),
    h("figcaption", { class: "small" }, B.note, " ", evs(B.refs)));
}
function renderRecords() {
  const R = D.records, host = $("#rec-body");
  $("#h-rec").textContent = R.title; $("#rec-lede").textContent = R.lede;
  // newest year first, so a phone shows the recent years without scrolling
  const head = h("tr", null, h("th", { scope: "col" }, "Board"), [...R.years].reverse().map((y) => h("th", { scope: "col" }, y)));
  const body = R.grid.map((row) => h("tr", null, h("th", { scope: "row" }, row.body),
    [...row.cells].reverse().map((c) => c.held
      ? h("td", { class: "mg" + (c.minutes < c.held ? " gap" : "") + (c.focus ? " focus" : "") }, h("span", { class: "mg-n" }, c.minutes + " of " + c.held),
          h("span", { class: "mg-bar", "aria-hidden": "true" }, c.minutes ? h("span", { class: "on", style: "flex:" + c.minutes + " 1 0" }) : null,
            c.held > c.minutes ? h("span", { class: "off", style: "flex:" + (c.held - c.minutes) + " 1 0" }) : null))
      : h("td", { class: "mg empty" }, h("span", { class: "sr" }, "no meetings listed"), h("span", { "aria-hidden": "true" }, "·")))));
  host.append(h("h3", null, R.grid_title), h("p", { class: "takeaway" }, R.grid_takeaway),
    h("div", { class: "tbl-wrap" }, h("table", { class: "mgrid" },
      h("caption", { class: "sr" }, R.grid_title + ": meetings with posted minutes, out of meetings held, by year"), h("thead", null, head), h("tbody", null, body))),
    h("p", { class: "hint" }, "Newest year first. Swipe the table sideways for earlier years."),
    h("div", { class: "mg-key small" }, h("span", null, h("span", { class: "sw on" }), "minutes posted"), h("span", null, h("span", { class: "sw off" }), "no minutes posted")),
    h("p", { class: "small", style: "margin-top:8px;max-width:78ch" }, R.grid_note, " ", evs(R.grid_refs)),
    h("div", { class: "mynote2" }, h("b", null, R.callout.title), h("p", { style: "margin:4px 0 6px" }, gradeChip(R.callout.grade), " ", R.callout.text, " ", evs(R.callout.refs))));
  host.append(benchFig(R.bench));
  // outside checks: what a court, a county board, the State and the auditor found; each card opens its documents and records
  host.append(h("h3", { id: "outside", style: "margin-top:28px" }, R.outside_title), h("p", { class: "takeaway" }, R.outside_lede),
    h("ol", { class: "out-list" }, R.outside.map((o) => h("li", { class: "out-card" },
      h("p", { class: "out-who" }, h("b", null, o.who), h("span", { class: "small muted" }, " · " + o.when)),
      h("blockquote", { class: "q out-q" }, "“" + o.said + "”"),
      h("p", { class: "small" }, gradeChip(o.grade), " ", o.text),
      h("button", { class: "btn out-btn", type: "button", on: { click: () => openSources(o.who + ", " + o.when, o.refs, o.links) } }, "Read the documents (" + o.refs.length + " records)")))),
    h("p", { class: "small", style: "max-width:78ch" }, gradeChip(R.outside_cleared.grade), " ", R.outside_cleared.text, " ", evs(R.outside_cleared.refs)));
  host.append(h("h3", { style: "margin-top:28px" }, R.rows_title),
    h("ul", { class: "rec-list" }, R.rows.map((r) => h("li", null,
      h("span", { class: "st-chip st-" + r.status }, R.labels[r.status]),
      h("div", { class: "rec-main" }, h("b", null, r.record), h("span", { class: "small muted" }, " · " + r.where),
        h("p", null, gradeChip(r.grade), " ", r.text, " ", evs(r.refs)))))),
    h("p", { class: "small", style: "margin-top:12px" }, R.ask, " ", evs(R.ask_refs)));
}
/* ---------- our view: the one opinion section, kept apart from the evidence ---------- */
const MARK = { shown: "✓", reading: "≈", missing: "?" };
const usd2 = (v) => "$" + (v / 1e6).toFixed(2) + " million";
const usdS = (v) => "$" + (v / 1e6).toFixed(2).replace(/0$/, "") + " million";
const shortFirm = (s) => s.replace("Inglesino, Webster, Wyciskala & Taylor", "Inglesino Taylor (old name)");
function figKey(items) {
  return h("div", { class: "legend" }, items.map(([cls, text]) => h("span", null, h("span", { class: "sw " + cls }), text)));
}
/* 777: every value the record puts on the property, in time order, on one scale */
function viewLadder(F) {
  const max = Math.max(...F.ladder.map((r) => r.value)), at = Object.fromEntries(F.ladder.map((r) => [r.key, r.value]));
  const KIND = { books: "The Township’s own valuations", paid: "What the group paid", price: "What the Township agreed to pay" };
  // the two honest comparisons: the gain on paper before any work, and the price against the Township's value of the finished building
  const ANN = { appraisal: "↑ " + usdS(at.appraisal - at.deeds) + " more than the group paid a year earlier, before any work was done",
                books2026: "↑ The Township’s price is " + usdS(at.price - at.books2026) + " more than its own tax books value the finished building" };
  return h("figure", { class: "t-fig" },
    h("h4", null, "A year after the group paid " + usdS(at.deeds) + ", the Township agreed to pay " + usdS(at.price)),
    h("p", { class: "fig-sub" }, "Every value the public record puts on 777 Bloomfield Avenue and the corner lot, oldest first. About $7 million of the Township’s price was for renovation the sellers would do."),
    figKey([["k-paid", KIND.paid], ["k-price", KIND.price], ["k-books", KIND.books]]),
    h("div", { class: "bars ladder", role: "img", "aria-label": "Values in time order: " + F.ladder.map((r) => r.label + ", " + usd2(r.value)).join("; ") },
      F.ladder.flatMap((r) => {
        const row = h("div", { class: "bar-row", tabindex: "0" }, h("span", null, r.label),
          h("div", { class: "track" }, h("div", { class: "fill k-" + r.kind, style: "width:" + (100 * r.value / max) + "%" })), h("span", { class: "val" + (r.kind === "books" ? "" : " strong") }, usdS(r.value)));
        tipOn(row, () => [h("b", null, usd2(r.value)), " ", r.label.toLowerCase(), ". ", KIND[r.kind], "."]);
        srcMark(row, r.label + ": " + usd2(r.value), r.refs);
        return ANN[r.key] ? [row, h("div", { class: "bar-row ann-row" }, h("span"), h("p", { class: "ann" }, ANN[r.key]), h("span"))] : [row];
      })),
    h("figcaption", { class: "small" }, "Tax-book values are the assessment divided by the State’s ratio for that year. The 2023 value is from before the sale."),
    h("details", { class: "tv" }, h("summary", null, "Show as a table"),
      h("div", { class: "tbl-wrap" }, h("table", null, h("thead", null, h("tr", null, h("th", null, "What"), h("th", { class: "n" }, "Value"), h("th", null, "Records"))),
        h("tbody", null, F.ladder.map((r) => h("tr", null, h("td", null, r.label), h("td", { class: "n" }, f0(r.value)), h("td", null, evs(r.refs)))))))));
}
/* 777 in time: the dated record, and the payments to the sellers climbing while no deed to the Township is recorded */
function viewTimeline(F) {
  const T = F.timeline, host = h("div", { class: "tl777" });
  const total = T.payments.reduce((s, p) => s + p.amount, 0), last = T.payments[T.payments.length - 1].date;
  const draw = () => {
    host.replaceChildren();
    const W = Math.max(300, Math.floor(host.getBoundingClientRect().width || 640)), narrow = W < 560, H = narrow ? 250 : 260;
    const m = { l: narrow ? 46 : 62, r: 14, t: 52, b: 26 };
    const x = d3.scaleTime().domain(T.domain.map(day)).range([m.l, W - m.r]);
    const y = d3.scaleLinear().domain([0, T.price]).range([H - m.b, m.t + 22]);
    const svg = sv("svg", { viewBox: "0 0 " + W + " " + H, width: W, height: H, role: "img", "aria-label": "Payments to the 777 sellers rose to " + usd2(total) + " between January and September 2025; the numbered events are listed below the chart." });
    // the years on the axis
    for (let yr = +T.domain[0].slice(0, 4) + 1; yr <= 2026; yr++) { const xx = x(day(yr + "-01-01")); svg.append(sv("line", { class: "tl-grid", x1: xx, x2: xx, y1: m.t, y2: H - m.b }), sv("text", { class: "tl-ax", x: xx + 3, y: H - 8 }, String(yr))); }
    // no deed to the Township from the purchase to the end of the State's file
    const nd0 = x(day("2025-01-07")), nd1 = x(day("2026-06-30"));
    svg.append(sv("rect", { class: "tl-nodeed", x: nd0, y: m.t + 22, width: nd1 - nd0, height: H - m.b - m.t - 22 }),
      sv("text", { class: "tl-ax", x: nd0 + 4, y: H - m.b - 6 }, narrow ? "No deed to the Township" : "No deed to the Township recorded (State file, through June 2026)"));
    // the price line and the payments, as a running total
    svg.append(sv("line", { class: "tl-price", x1: x(day("2025-01-07")), x2: W - m.r, y1: y(T.price), y2: y(T.price) }),
      sv("text", { class: "tl-ax", x: m.l - 4, y: y(T.price) + 4, "text-anchor": "end" }, "$9.8M"),
      sv("text", { class: "tl-ax", x: m.l - 4, y: H - m.b, "text-anchor": "end" }, "$0"));
    let run = 0; const pts = [[x(day(T.domain[0])), y(0)], [x(day(T.payments[0].date)), y(0)]];
    T.payments.forEach((p) => { pts.push([x(day(p.date)), y(run)]); run += p.amount; pts.push([x(day(p.date)), y(run)]); });
    pts.push([W - m.r, y(run)]);
    let cum = 0; const dots = T.payments.map((p) => { cum += p.amount; const c = sv("circle", { class: "tl-paydot", cx: x(day(p.date)), cy: y(cum), r: 5 });
      tipOn(c, () => [h("b", null, fd(p.date)), ": " + f0(p.amount) + " to the sellers. Click for the bill list."]); return srcMark(c, "Payment of " + f0(p.amount) + " on the bill list of " + fd(p.date), ["F014"], [["Bill list, " + fd(p.date), p.url]]); });
    svg.append(sv("path", { class: "tl-paid", d: "M" + pts.map((q) => q.join(",")).join("L") }), ...dots,
      sv("text", { class: "tl-lab", x: x(day(last)) + 6, y: y(run) + 16 }, (narrow ? usdS(total).replace(" million", "M") : usd2(total)) + " paid"));
    // numbered events on a strip above
    const x0 = x(day(T.domain[0]));
    T.events.forEach((e, i) => { const early = day(e.date) < day(T.domain[0]), xx = early ? x0 : x(day(e.date)), yy = 12 + (i % 3) * 14;
      if (early) svg.append(sv("text", { class: "tl-ax", x: x0 + 11, y: yy + 4 }, "← " + e.date.slice(0, 4)));
      const g = sv("g", { class: "tl-ev", transform: "translate(" + xx + "," + yy + ")" }, sv("circle", { r: 8 }), sv("text", { y: 4, "text-anchor": "middle" }, String(i + 1)));
      svg.append(sv("line", { class: "tl-tick", x1: xx, x2: xx, y1: yy + 8, y2: H - m.b }), g); tipOn(g, () => [h("b", null, fd(e.date)), " ", e.text]); srcMark(g, fd(e.date) + ": " + e.text, e.refs); });
    host.append(svg);
  };
  host.__draw = draw;
  requestAnimationFrame(() => { if (host.getBoundingClientRect().width) draw(); }); addEventListener("resize", () => { if (host.isConnected && host.getBoundingClientRect().width) draw(); });
  return h("figure", { class: "t-fig" },
    h("h4", null, "The Township paid the sellers " + usdS(total) + " in eight months; the State's file shows no deed to the Township"),
    h("p", { class: "fig-sub" }, "The dated record of the deal, numbered, with the payments to the sellers as a running total. The shaded span starts at the purchase and runs to the end of the State's sales file. Event 1 is in 2021, before the chart begins."),
    host,
    h("ol", { class: "tl-events" }, T.events.map((e) => h("li", null, h("b", null, fd(e.date) + ". "), e.text, " ", evs(e.refs)))),
    h("details", { class: "tv" }, h("summary", null, "Show the payments as a table"),
      h("div", { class: "tbl-wrap" }, h("table", null, h("thead", null, h("tr", null, h("th", null, "Bill list"), h("th", { class: "n" }, "Paid"), h("th", { class: "n" }, "Running total"))),
        h("tbody", null, (() => { let r = 0; return T.payments.map((p) => { r += p.amount; return h("tr", null, h("td", null, extLink(p.url, fd(p.date))), h("td", { class: "n" }, f0(p.amount)), h("td", { class: "n" }, f0(r))); }); })())))));
}
/* change orders: what each no-bid contract was awarded at, and what was added later */
/* recusal: the statement beside the three bill-list votes that paid the sellers */
function viewRecusal(F) {
  const R = F.recusal, max = Math.max(...R.votes.map((v) => v.amount)), total = R.votes.reduce((t, v) => t + v.amount, 0);
  return h("figure", { class: "t-fig rc-fig" },
    h("h4", null, "“I recused myself from every vote” — the minutes show the same commissioner seconding and voting Aye on three bill lists that paid the sellers " + usdS(total)),
    h("p", { class: "fig-sub" }, "What was said, beside what the minutes record. Click a vote or the quotation for its record."),
    h("div", { class: "rc-grid" },
      srcMark(h("div", { class: "rc-panel rc-said" }, h("p", { class: "rc-h" }, "What was said · " + fd(R.date)), h("blockquote", { class: "rc-q" }, /[.!?]$/.test(R.quote) ? R.quote : R.quote + "."),
        h("p", { class: "small" }, "Commissioner Tucci, answering a resident at a Board meeting. In the same answer: a brother is part of the group that bought the property.")),
        "The statement of " + fd(R.date), [R.ref, ...R.also]),
      h("div", { class: "rc-panel" }, h("p", { class: "rc-h" }, "What the minutes show · " + fd(R.votes[0].date).replace(/, \d{4}$/, "") + " to " + fd(R.votes[R.votes.length - 1].date)),
        h("div", { class: "rc-votes", role: "img", "aria-label": R.votes.map((v) => fd(v.date) + ": " + f0(v.amount) + ", seconded and voted Aye").join("; ") },
          R.votes.map((v) => srcMark(h("div", { class: "rc-vote" }, h("span", { class: "rc-d" }, fd(v.date)), h("span", { class: "rc-bar" }, h("i", { style: "width:" + (100 * v.amount / max) + "%" })),
            h("span", { class: "rc-amt" }, f0(v.amount)), h("span", { class: "rc-what" }, "Bill list paying 777 Nutley, LLC · seconded ", h("span", { class: "rc-aye" }, "Aye"))),
            fd(v.date) + ": " + f0(v.amount) + " to the sellers; seconded and voted Aye", [v.ref], [["Minutes of " + fd(v.date), v.url]]))),
        h("div", { class: "rc-total" }, h("span", null, "Paid to the sellers on those three votes"), h("span", null, f0(total))))),
    h("figcaption", { class: "small" }, "Where the commissioner did step aside: abstained on the purchase and bond ordinances on January 7, 2025. ", evs(R.stepped_aside),
      " Their side: a bill list is one vote on many payments at once; the minutes record no exception for these lines."));
}
function viewGrowth(F) {
  const max = Math.max(...F.growth.map((g) => g.awarded + g.added)), L = F.law_totals;
  return h("figure", { class: "t-fig" },
    h("h4", null, F.growth.length + " no-bid contracts grew by half or more after the Board approved them"),
    h("p", { class: "fig-sub" }, "On the " + L.contracts + " no-bid contracts of the two law firms that lead this list, the Board approved " + f0(L.awarded) +
      " at the start. Change orders later added " + f0(L.added) + ", more than the awards themselves."),
    figKey([["k-awarded", "Approved at the start"], ["k-added", "Added later by change orders"]]),
    h("div", { class: "bars growth", role: "img", "aria-label": F.growth.map((g) => shortFirm(g.firm) + ", resolution " + g.resolution + ": " + f0(g.awarded) + " awarded, " + f0(g.added) + " added").join("; ") },
      F.growth.map((g) => {
        const row = h("div", { class: "grow-row", tabindex: "0" },
          h("span", null, shortFirm(g.firm), h("span", { class: "small muted" }, " · Res. " + g.resolution)),
          h("div", { class: "stack" }, h("div", { class: "seg k-awarded", style: "flex:" + g.awarded + " 1 0" }), h("div", { class: "seg k-added", style: "flex:" + g.added + " 1 0" }),
            h("div", { class: "seg k-rest", style: "flex:" + (max - g.awarded - g.added) + " 1 0" })),
          h("span", { class: "val" }, f0(g.awarded + g.added), h("span", { class: "small muted add" }, "+" + f0(g.added))));
        tipOn(row, () => [h("b", null, shortFirm(g.firm)), " (" + g.year + "): awarded ", h("b", null, f0(g.awarded)), ", then ", String(g.steps), g.steps === 1 ? " change order adding " : " change orders adding ", h("b", null, f0(g.added)), "."]);
        srcMark(row, shortFirm(g.firm) + ", Res. " + g.resolution + ": " + f0(g.awarded) + " awarded, " + f0(g.added) + " added", F.growth_refs,
          [...(g.orig_url ? [["Award resolution " + g.resolution, g.orig_url]] : []), ...g.notices.map((u, k) => ["Change-order notice " + (k + 1) + " of " + g.notices.length, u])]);
        return row;
      })),
    h("figcaption", { class: "small" }, "From the Clerk’s posted change-order notices, 2021 to 2026, matched to each award resolution. ", evs(F.growth_refs)),
    h("details", { class: "tv" }, h("summary", null, "Show as a table"),
      h("div", { class: "tbl-wrap" }, h("table", null, h("thead", null, h("tr", null, h("th", null, "Firm"), h("th", null, "Award"), h("th", { class: "n" }, "Awarded"), h("th", { class: "n" }, "Added"), h("th", { class: "n" }, "Total"), h("th", null, "Change orders"))),
        h("tbody", null, F.growth.map((g) => h("tr", null, h("td", null, shortFirm(g.firm)), h("td", { class: "nw" }, "Res. " + g.resolution), h("td", { class: "n" }, f0(g.awarded)), h("td", { class: "n" }, f0(g.added)),
          h("td", { class: "n" }, f0(g.awarded + g.added)), h("td", null, g.orders))))))));
}
function flowFigure(F) {
  const box = (k, cls) => h("div", { class: "fl-box " + cls }, F.nodes[k]);
  const E = Object.fromEntries(F.edges.map((e) => [e.src + ">" + e.dst, e]));
  const edge = (key, cls, arrow) => { const e = E[key]; return h("div", { class: "fl-edge " + cls },
    h("span", { class: "fl-arrow", "aria-hidden": "true" }, arrow), h("span", { class: "fl-text" },
      key === "mt>twp" ? h("span", { class: "only-narrow" }, "Back to the Township, at the top: ") : null, gradeChip(e.grade), " ", e.text, " ", evs(e.refs))); };
  return h("figure", { class: "flow" },
    h("h3", null, F.title), h("p", { class: "fig-sub" }, F.lede),
    h("div", { class: "fl-grid" },
      box("twp", "fl-twp"), edge("twp>llc", "fl-e1 hot", "→"), box("llc", "fl-llc"),
      edge("mt>twp", "fl-e4 hot", "↑"), h("div", { class: "fl-mid", "aria-hidden": "true" }), edge("gt>llc", "fl-e2", "↑"),
      box("mt", "fl-mt"), edge("mt>gt", "fl-e3", "↔"), box("gt", "fl-gt")),
    h("figcaption", { class: "small" }, F.note, " ", evs(F.note_refs)));
}
function tacticCard(t, i, V) {
  const n = (k) => t.parts.filter((p) => p.status === k).length;
  const det = h("details", { class: "fam-block op-tactic", id: t.id, open: innerWidth >= 760 && i === 0 },
    h("summary", null, h("span", { class: "t-num" }, String(i + 1)), h("h3", null, t.name),
      h("span", { class: "t-meter" }, ["shown", "reading", "missing"].map((k) => n(k) ? h("span", { class: "t-chip", title: V.marks[k] }, h("span", { class: "t-mark t-" + k, "aria-hidden": "true" }, MARK[k]), " " + n(k), h("span", { class: "sr" }, " " + V.marks[k].toLowerCase())) : null))),
    h("p", { class: "t-plain" }, t.plain),
    h("figure", { class: "t-standard" }, h("blockquote", null, "“" + t.standard.quote + "”"), h("figcaption", null, t.standard.who, " ", evs(t.standard.refs))),
    h("ol", { class: "t-parts" }, t.parts.map((p) => h("li", { class: "t-" + p.status },
      h("span", { class: "t-mark t-" + p.status, title: V.marks[p.status] }, MARK[p.status], h("span", { class: "sr" }, V.marks[p.status] + ": ")),
      h("span", null, p.grade ? [gradeChip(p.grade), " "] : null, p.text, " ", evs(p.refs))))),
    t.figure.split("+").filter(Boolean).map((f) => ({ ladder: viewLadder, growth: viewGrowth, timeline: viewTimeline, recusal: viewRecusal })[f](V.figures)),
    h("p", { class: "op-their" }, h("b", null, "Their side: "), t.their_side, " ", evs(t.their_refs)),
    h("p", { class: "t-check" }, h("b", null, "Check it yourself: "), t.check, " ", evs(t.check_refs)),
    h("p", { class: "t-judge" }, h("b", null, V.judgment_label + ": "), t.judgment));
  det.addEventListener("toggle", () => { if (det.open) det.querySelectorAll(".tl777").forEach((x) => x.__draw && x.__draw()); });
  return det;
}
function renderOurView() {
  const V = D.our_view, host = $("#view-body");
  $("#view-label").textContent = V.label; $("#h-view").textContent = V.title; $("#view-lede").textContent = V.intro;
  host.append(h("p", { class: "op-thesis" }, V.thesis), flowFigure(V.flow),
    h("h3", { class: "t-h" }, V.tactics_title),
    h("div", { class: "t-howto" }, h("p", null, V.how_to_read),
      h("ul", { class: "t-key" }, ["shown", "reading", "missing"].map((k) => h("li", null, h("span", { class: "t-mark t-" + k, "aria-hidden": "true" }, MARK[k]), V.marks[k]))),
      h("p", { class: "small" }, V.how_note)),
    h("ol", { class: "t-index" }, V.tactics.map((t) => h("li", null, h("a", { href: "#" + t.id, on: { click: () => { const d = document.getElementById(t.id); if (d) d.open = true; } } }, t.name)))),
    h("div", { class: "fam-blocks" }, V.tactics.map((t, i) => tacticCard(t, i, V))),
    h("div", { class: "panel t-who" }, h("h3", null, V.who_title), h("p", null, V.who_lede),
      h("ul", { class: "t-who-list" }, V.who.map((w) => h("li", null, h("b", null, w.name), h("span", null, gradeChip(w.grade), " ", w.text, " ", evs(w.refs))))),
      h("p", { class: "t-who-all" }, gradeChip(V.who_all.grade), " ", V.who_all.text, " ", evs(V.who_all.refs))),
    h("div", { class: "panel t-tested" }, h("h3", null, V.tested_title), V.tested.map((x) => h("p", null, h("b", null, x.name + ". "), x.text, " ", evs(x.refs)))),
    h("div", { class: "two-col op-end" },
      h("div", { class: "panel" }, h("h3", null, V.not_saying_title), h("ul", { class: "op-list" }, V.not_saying.map((x) => h("li", null, x.text, " ", evs(x.refs))))),
      h("div", { class: "panel" }, h("h3", null, V.should_title), h("ol", { class: "op-list" }, V.should.map((x) => h("li", null, x.text, " ", evs(x.refs)))))));
}
function renderAct() {
  const A = D.plain.actions, host = $("#act-body");
  $("#h-act").textContent = A.title; $("#act-lede").textContent = A.intro;
  host.append(h("ol", { class: "steps" }, A.steps.map((s) => h("li", null, h("b", null, s.k), h("p", null, s.t, " ", evs(s.refs))))),
    h("div", { class: "panel qs" }, h("h3", null, A.questions_title), h("p", { class: "small" }, A.questions_note), h("ul", null, A.questions.map((q) => h("li", null, q)))));
}
function renderWords() {
  const G = D.plain.glossary;
  $("#h-words").textContent = G.title;
  $("#words-body").append(...G.terms.flatMap((t) => [h("dt", null, t.t), h("dd", null, t.d, " ", evs(t.refs))]));
}

/* ---------- cards ---------- */
function side(s, card, c) {
  const el = h("div", { class: "side" }, h("div", { class: "lab" }, s.label));
  (s.quotes || []).forEach((q) => el.append(h("blockquote", { class: "q" }, "“" + q.text + "”", " ", evBtn(q.id))));
  (s.lines || []).forEach((l) => el.append(h("p", { style: "margin:0 0 8px" }, h("b", null, fd(l.date) + ": "), l.what, h("br"), h("span", { class: "small" }, l.who + ": " + l.vote + " "), evBtn(l.id))));
  if (s.gifts && c) el.append(h("div", { class: "rows" }, c.gifts.map((g) => h("button", { class: "gift", type: "button", on: { click: () => openGift(g, c) } }, h("b", null, fd(g.date) + " · " + f0(g.amount)), h("br"), g.donor + " → Commissioner " + g.to))));
  if (s.caption) el.append(h("p", { class: "cap" }, s.caption));
  return el;
}
function plainLine(card) {
  return h("div", { class: "plainline" }, h("p", { class: "pl" }, card.plain), card.sowhat ? h("p", { class: "why" }, h("b", null, "Why it matters: "), card.sowhat) : null);
}
function pvCard(card, c) {
  const root = h("div", { class: "pv", id: c ? "pv-" + card.id : null }, h("h4", null, card.headline), h("div", { class: "two" }, side(card.left, card, c), side(card.right, card, c)));
  const dl = [];
  const add = (k, v) => { if (v) { dl.push(h("dt", null, k)); dl.push(h("dd", null, v)); } };
  add("Scale", card.scale);
  if (c) add("Base rate", D.cards.base_rate);
  add("Also", card.also);
  if (card.reconcile && card.reconcile.length) add("What could explain it", h("ul", null, card.reconcile.map((r) => h("li", null, r))));
  add("What would settle it", card.settle);
  add("Ask for it", card.ask ? card.ask + " (analysis/opra-requests.md)" : "");
  root.append(h("dl", null, dl));
  root.append(h("p", { class: "small", style: "margin:0;padding:10px 16px 0;border-top:1px solid var(--hair)" }, h("b", null, "Response from the named party: "), "none yet. They have not been asked."));
  root.append(h("div", { class: "foot", style: "border-top:0" }, grades(card.grades), card.refs.length ? h("span", { class: "small" }, "Records: ", card.refs.map((r) => [evBtn(r), " "])) : null, h("span", { class: "small muted" }, card.detail)));
  return root;
}
function plainCard(card) {
  const rows = [["What the record shows", card.shows], ["Scale", card.scale], ["What would settle it", card.settle], ["Ask for it", card.ask ? card.ask + " (analysis/opra-requests.md)" : ""]].filter((r) => r[1]);
  return h("div", { class: "body" }, h("div", { class: "row2" }, rows.map(([k, v]) => [h("b", null, k), h("span", null, v)])),
    h("div", { class: "foot", style: "display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center" }, grades(card.grades), card.refs.length ? h("span", { class: "small" }, "Records: ", card.refs.map((r) => [evBtn(r), " "])) : null, h("span", { class: "small muted" }, card.detail)));
}
let cardFilter = "all";
function renderCards() {
  const filt = $("#card-filters");
  filt.replaceChildren();
  const kinds = [{ id: "all", title: "All 19" }].concat(D.cards.kinds);
  kinds.forEach((k) => filt.append(h("button", { class: "btn", type: "button", "aria-pressed": String(cardFilter === k.id), on: { click: () => { cardFilter = k.id; renderCards(); } } },
    k.title + (k.id === "all" ? "" : " (" + D.cards.cards.filter((c) => c.kind === k.id).length + ")"))));
  const host = $("#card-list"); host.replaceChildren();
  D.cards.kinds.filter((k) => cardFilter === "all" || cardFilter === k.id).forEach((k) => {
    const list = h("div", { class: "cardlist" });
    D.cards.cards.filter((c) => c.kind === k.id).forEach((c) => {
      const cs = c.case ? D.cases.find((z) => z.id === c.case) : null;
      list.append(h("details", { class: "ci", id: "card-" + c.id }, h("summary", null, h("span", { class: "id" }, c.id), h("span", { class: "hd" }, c.plain || c.headline), h("span", { class: "sc" }, c.sowhat || c.scale || "")),
        c.kind === "paper" ? h("div", { class: "body" }, pvCard(c, cs), cs ? h("p", { class: "small" }, h("a", { href: "#case-" + cs.id }, "See the timeline for this case")) : null) : h("div", null, h("p", { class: "exact" }, h("b", null, "In exact terms: "), c.headline), plainCard(c))));
    });
    host.append(h("div", { class: "kind" }, h("h3", null, k.title), h("p", null, k.blurb), list));
  });
  openFromHash();
}
function renderNothing() { $("#nothing-list").append(...D.cards.nothing_found.map((n) => h("li", null, n.text, " ", h("span", { class: "small muted" }, n.detail)))); }
function openFromHash() {
  const id = decodeURIComponent(location.hash.slice(1));
  const el = id && document.getElementById(id);
  if (el && el.tagName === "DETAILS") { el.open = true; setTimeout(() => el.scrollIntoView({ block: "start" }), 0); }
}

/* ---------- explorer ---------- */
const TIER = { "1": "Township government", "2": "Boards, committees and the school board", "3a": "State, county and regional bodies", "3b": "Firms, owners and deals" };
const SHAPE = (type) => (type === "person" || type === "role" ? "circle" : (type === "company" || type === "organization" || type === "agency" || type === "government") ? "square" : "diamond");
const xs = { view: innerWidth < 760 ? "list" : "graph", layers: new Set([1, 2, 3, 4, 5, 6]), grades: new Set(["A", "B", "C"]), q: "", sel: null, case: "c777" };
function renderExplorer() {
  const N = D.network, G = N.guide, host = $("#explorer"), byId = Object.fromEntries(N.nodes.map((n) => [n.id, n]));
  $("#explore-lede").textContent = N.nodes.length + " offices, boards, people and firms, and the " + N.links.length + " links between them that a document records. A solid line is documented (A or B); a dashed line is my inference (C). A few people were left out of this draft for privacy. Start with a case, or open the whole web.";
  host.replaceChildren();
  // guided cases: each shows one part of the web, what it shows, and what to note when checking it
  const C = G.cases.find((c) => c.id === xs.case) || null, inCase = C ? new Set(C.nodes) : null;
  const pick = (id) => { xs.case = id; xs.sel = null; renderExplorer(); };
  host.append(h("div", { class: "xp-cases", role: "group", "aria-label": G.title },
    h("span", { class: "xp-cases-h" }, G.title + ":"),
    G.cases.map((c) => h("button", { class: "btn chipf", type: "button", "aria-pressed": String(xs.case === c.id), on: { click: () => pick(c.id) } }, c.title)),
    h("button", { class: "btn chipf", type: "button", "aria-pressed": String(!C), on: { click: () => pick(null) } }, "The whole web")));
  const bar = h("div", { class: "xp-bar" });
  bar.append(h("button", { class: "btn", type: "button", "aria-pressed": String(xs.view === "graph"), on: { click: () => { xs.view = "graph"; renderExplorer(); } } }, "Graph"),
    h("button", { class: "btn", type: "button", "aria-pressed": String(xs.view === "list"), on: { click: () => { xs.view = "list"; renderExplorer(); } } }, "List"),
    h("input", { type: "search", placeholder: "Search a name", "aria-label": "Search a name", value: xs.q, on: { input: (e) => { xs.q = e.target.value; clearTimeout(renderExplorer.t); renderExplorer.t = setTimeout(() => { renderExplorer(); const i = $("#explorer input[type=search]"); if (i) { i.focus(); i.setSelectionRange(xs.q.length, xs.q.length); } }, 250); } } }));
  host.append(bar);
  const chips = h("div", { class: "xp-bar", role: "group", "aria-label": "Show these kinds of links" });
  const SHORT = { 1: "Governance", 2: "Money", 3: "Property", 4: "Regional", 5: "Family ties", 6: "Pay-to-play" };
  Object.entries(N.layers).forEach(([k, t]) => chips.append(h("button", { class: "btn chipf", type: "button", title: t, "aria-pressed": String(xs.layers.has(+k)), on: { click: () => { xs.layers.has(+k) ? xs.layers.delete(+k) : xs.layers.add(+k); renderExplorer(); } } }, SHORT[k] || t)));
  ["A", "B", "C"].forEach((g) => chips.append(h("button", { class: "btn chipf", type: "button", "aria-pressed": String(xs.grades.has(g)), on: { click: () => { xs.grades.has(g) ? xs.grades.delete(g) : xs.grades.add(g); renderExplorer(); } } }, "Grade " + g)));
  host.append(chips);
  const vis = N.links.filter((l) => xs.grades.has(l.grade) && l.layers.some((x) => xs.layers.has(x)) && (!inCase || (inCase.has(l.s) && inCase.has(l.t))));
  if (C) {
    const linkById = Object.fromEntries(N.links.map((l) => [l.id, l]));
    const refs = (lst) => lst.map((r) => [linkById[r] ? h("button", { class: "ev lk", type: "button", title: "Open link " + r, on: { click: () => openLink(linkById[r], vis, byId) } }, "link " + r) : evBtn(r), " "]);
    host.insertBefore(h("div", { class: "xp-case", "aria-live": "polite" }, h("h3", null, C.title), h("p", null, C.summary),
      h("h4", null, "What to note when checking this part of the web"),
      h("ol", null, C.notes.map((n) => h("li", null, n.text, " ", refs(n.refs)))),
      h("p", { class: "small" }, h("b", null, "What would settle it: "), C.settle.text, " ", refs(C.settle.refs))), bar);
  }
  const q = xs.q.trim().toLowerCase();
  const match = (n) => !q || (n.name + " " + n.short + " " + n.role).toLowerCase().includes(q);
  const deg = {}; vis.forEach((l) => { deg[l.s] = (deg[l.s] || 0) + 1; deg[l.t] = (deg[l.t] || 0) + 1; });
  const nodes = N.nodes.filter((n) => deg[n.id]);
  if (xs.view === "list") renderList(host, nodes, vis, byId, match);
  else renderGraph(host, nodes, vis, byId, match, deg);
  host.append(h("div", { class: "xp-legend" }, h("span", null, h("i", { class: "sw", style: "background:var(--blue)" }), TIER["1"]), h("span", null, h("i", { class: "sw", style: "background:var(--aqua)" }), TIER["2"]),
    h("span", null, h("i", { class: "sw", style: "background:var(--seg-dark)" }), TIER["3a"]), h("span", null, h("i", { class: "sw", style: "background:var(--surface);border:2px solid var(--ink)" }), TIER["3b"]),
    h("span", null, "Circle: person · Square: firm or agency · Diamond: office, board, place")));
}
function nodeDetail(n, vis, byId) {
  const mine = vis.filter((l) => l.s === n.id || l.t === n.id);
  const k = [h("p", { class: "small" }, n.role), h("p", null, n.desc),
    h("p", { class: "small" }, h("b", null, mine.length + (mine.length === 1 ? " documented link" : " documented links"))),
    h("div", { style: "display:grid;gap:6px" }, mine.map((l) => { const o = byId[l.s === n.id ? l.t : l.s]; return h("button", { class: "btn", type: "button", style: "justify-content:flex-start;text-align:left;border-radius:10px;min-height:44px", on: { click: () => openLink(l, vis, byId) } },
      gradeChip(l.grade), (l.s === n.id ? " " : " ← ") + l.type.replace(/_/g, " ") + (l.s === n.id ? " → " : " ") + o.short); }))];
  showDrawer(n.name, k);
}
function openLink(l, vis, byId) {
  const a = byId[l.s], b = byId[l.t];
  const k = [h("div", { class: "grades" }, gradeChip(l.grade), h("span", null, GT[l.grade])), h("p", null, h("b", null, a.name), " " + l.type.replace(/_/g, " ") + " ", h("b", null, b.name)),
    kv([["What it says", l.label], ["Detail", l.detail], ["Amount", l.amount], ["Date", l.date], ["Authority", l.authority], ["Kind of link", l.layers.map((x) => D.network.layers[x]).join("; ")]])];
  if (l.quote) k.push(h("blockquote", { class: "q" }, "“" + l.quote + "”"));
  if (l.url) k.push(h("p", null, extLink(l.url, "Open the source document")));
  if (l.note) k.push(h("div", { class: "mynote" }, h("b", null, "My note"), l.note));
  k.push(h("p", { class: "small muted" }, "Link " + l.id + " in data/relationships.csv"));
  showDrawer("Link " + l.id, k);
}
function renderList(host, nodes, vis, byId, match) {
  const list = h("div", { class: "xp-list" });
  Object.entries(TIER).forEach(([t, title]) => {
    const ns = nodes.filter((n) => n.tier === t && match(n));
    if (!ns.length) return;
    list.append(h("div", { style: "padding:10px 14px;background:var(--bg);font-weight:600;font-size:.875rem;color:var(--ink2)" }, title + " (" + ns.length + ")"));
    ns.forEach((n) => {
      const mine = vis.filter((l) => l.s === n.id || l.t === n.id);
      list.append(h("details", null, h("summary", null, h("span", null, h("b", null, n.name)), h("span", { class: "small" }, mine.length + (mine.length === 1 ? " link" : " links"))),
        h("div", { class: "links" }, h("div", { class: "small" }, n.role), mine.map((l) => { const o = byId[l.s === n.id ? l.t : l.s]; return h("button", { type: "button", on: { click: () => openLink(l, vis, byId) } }, gradeChip(l.grade), (l.s === n.id ? " " : " ← ") + l.type.replace(/_/g, " ") + (l.s === n.id ? " → " : " ") + o.name); }))));
    });
  });
  host.append(list);
}
function renderGraph(host, nodes, vis, byId, match, deg) {
  const frame = h("div", { class: "xp-frame" });
  host.append(frame);
  const W = Math.max(320, Math.floor(frame.getBoundingClientRect().width || host.getBoundingClientRect().width || 640)), H = nodes.length <= 20 ? (W < 560 ? 600 : 520) : (W < 560 ? 760 : 680);
  const order = ["KELLY", "EVANS", "PETRACCO", "SCARPELLI", "TUCCI"], dep = { KELLY: "PAH", EVANS: "RF", PETRACCO: "PS", SCARPELLI: "PW", TUCCI: "PPP" };
  const nd = nodes.map((n) => Object.assign({}, n));
  const idx = Object.fromEntries(nd.map((n) => [n.id, n]));
  order.forEach((id, i) => { const n = idx[id]; if (n) { n.fx = W * (0.1 + 0.2 * i); n.fy = 56; } const d = idx[dep[id]]; if (d) { d.fx = W * (0.1 + 0.2 * i); d.fy = 200; } });
  if (idx.BOC) { idx.BOC.fx = W / 2; idx.BOC.fy = 128; }
  const links = vis.filter((l) => idx[l.s] && idx[l.t]).map((l) => Object.assign({}, l, { source: l.s, target: l.t }));
  const tY = { "1": 340, "2": 450, "3a": 590, "3b": 560 }, tX = (n) => (n.tier === "3a" ? W * 0.84 : n.tier === "3b" ? W * 0.34 : W * 0.5);
  nd.forEach((n, i) => { if (n.fx == null) { n.x = tX(n) + ((i * 37) % 160) - 80; n.y = (tY[n.tier] || 450) + ((i * 53) % 80) - 40; } });
  const rOf = (n) => (n.id === "BOC" ? 14 : order.includes(n.id) ? 11 : n.tier === "1" ? 8 : 7);
  const sim = d3.forceSimulation(nd).force("link", d3.forceLink(links).id((d) => d.id).distance(78).strength(0.45)).force("charge", d3.forceManyBody().strength(-300))
    .force("collide", d3.forceCollide((n) => rOf(n) + 16)).force("y", d3.forceY((n) => tY[n.tier] || 450).strength(0.06)).force("x", d3.forceX(tX).strength(0.03)).stop();
  for (let i = 0; i < 500; i++) sim.tick();
  nd.forEach((n) => { n.x = Math.max(28, Math.min(W - 28, n.x)); n.y = Math.max(24, Math.min(H - 30, n.y)); });
  // labels: place each where it collides with no other label and no node; the rest show on hover or selection
  const rects = nd.map((n) => ({ n, x: n.x - rOf(n) - 3, y: n.y - rOf(n) - 3, w: 2 * rOf(n) + 6, h: 2 * rOf(n) + 6 })), placed = [];
  const hit = (a, b) => a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
  nd.slice().sort((a, b) => (a.tier === "1" ? 0 : 1) - (b.tier === "1" ? 0 : 1) || (deg[b.id] || 0) - (deg[a.id] || 0)).forEach((n) => {
    const r = rOf(n), w = n.short.length * 5.8 + 6, t = 13;
    const cands = [{ dx: -w / 2, dy: r + 3, a: "middle", tx: 0, ty: r + 13 }, { dx: -w / 2, dy: -r - 3 - t, a: "middle", tx: 0, ty: -r - 6 }, { dx: r + 4, dy: -t / 2, a: "start", tx: r + 5, ty: 4 }, { dx: -r - 4 - w, dy: -t / 2, a: "end", tx: -r - 5, ty: 4 }];
    n.lab = null;
    for (const c of cands) {
      const q = { x: n.x + c.dx, y: n.y + c.dy, w, h: t };
      if (q.x < 2 || q.x + q.w > W - 2 || q.y < 2 || q.y + q.h > H - 2) continue;
      if (placed.some((p) => hit(p, q)) || rects.some((p) => p.n !== n && hit(p, q))) continue;
      placed.push(q); n.lab = c; break;
    }
  });
  const svg = sv("svg", { viewBox: "0 0 " + W + " " + H, width: W, height: H, role: "group", "aria-label": "Network of documented ties. A list of the same links is under the List button." });
  const g = sv("g");
  svg.append(g);
  const lg = sv("g"), ng = sv("g"); g.append(lg, ng);
  const lEls = links.map((l) => { const e = sv("line", { class: "xp-link" + (l.grade === "C" ? " c" : ""), x1: l.source.x, y1: l.source.y, x2: l.target.x, y2: l.target.y }); lg.append(e); return [l, e]; });
  const nEls = new Map();
  const select = (id) => {
    xs.sel = id;
    const nb = new Set([id]); links.forEach((l) => { if (l.source.id === id || l.target.id === id) { nb.add(l.source.id); nb.add(l.target.id); } });
    nEls.forEach((el, nid) => { el.g.classList.toggle("dim", !!id && !nb.has(nid)); el.lab.style.display = (!id ? el.always : nb.has(nid)) ? "" : "none"; });
    lEls.forEach(([l, e]) => { const on = id && (l.source.id === id || l.target.id === id); e.classList.toggle("on", !!on); e.classList.toggle("dim", !!id && !on); });
  };
  nd.forEach((n) => {
    const r = rOf(n), shape = SHAPE(n.type), dimMatch = !!xs.q && !match(n);
    const sh = shape === "circle" ? sv("circle", { class: "shape", r }) : shape === "square" ? sv("rect", { class: "shape", x: -r, y: -r, width: 2 * r, height: 2 * r, rx: 2 }) : sv("path", { class: "shape", d: "M0," + (-r - 2) + " L" + (r + 2) + ",0 L0," + (r + 2) + " L" + (-r - 2) + ",0 z" });
    const c = n.lab || { a: "middle", tx: 0, ty: r + 13 }, always = !!n.lab;
    const lab = sv("text", { class: "xp-lab", x: c.tx, y: c.ty, "text-anchor": c.a, style: always ? "" : "display:none" }, n.short);
    const el = sv("g", { class: "xp-node t" + n.tier + (dimMatch ? " dim" : ""), transform: "translate(" + n.x + "," + n.y + ")", tabindex: "0", role: "button", "aria-label": n.name + ", " + (deg[n.id] || 0) + ((deg[n.id] || 0) === 1 ? " link" : " links") + ". Open details." }, sh, lab);
    nEls.set(n.id, { g: el, lab, always });
    const open = () => { select(n.id); nodeDetail(byId[n.id], vis, byId); };
    el.addEventListener("click", (e) => { e.stopPropagation(); open(); });
    el.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); } });
    el.addEventListener("pointerenter", () => { if (!xs.sel) lab.style.display = ""; });
    el.addEventListener("pointerleave", () => { if (!xs.sel && !always) lab.style.display = "none"; });
    ng.append(el);
  });
  lEls.forEach(([l, e]) => { e.style.cursor = "pointer"; e.setAttribute("stroke-width", 1.4); e.addEventListener("click", (ev) => { ev.stopPropagation(); openLink(l, vis, byId); }); tipOn(e, () => [h("b", null, l.type.replace(/_/g, " ")), " (" + l.grade + ")", h("br"), l.label]); });
  svg.addEventListener("click", () => select(null));
  const zoom = d3.zoom().scaleExtent([0.6, 4]).on("zoom", (ev) => g.setAttribute("transform", ev.transform.toString()));
  d3.select(svg).call(zoom).on("dblclick.zoom", null);
  frame.append(svg);
  if (xs.sel && nEls.has(xs.sel)) select(xs.sel);
}

/* ---------- theme, nav, resize ---------- */
function setupTheme() {
  const btn = $("#theme"), modes = ["auto", "light", "dark"];
  let i = 0;
  try { const v = localStorage.getItem("theme"); if (modes.includes(v)) i = modes.indexOf(v); } catch (e) { /* storage blocked */ }
  const apply = () => { const m = modes[i]; if (m === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", m); btn.textContent = "Theme: " + m; try { localStorage.setItem("theme", m); } catch (e) { /* ignore */ } };
  btn.addEventListener("click", () => { i = (i + 1) % 3; apply(); });
  apply();
}
function setupNav() {
  const links = $$("nav.sec a"), secs = links.map((a) => $(a.getAttribute("href"))).filter(Boolean);
  if (!("IntersectionObserver" in window)) return;
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) links.forEach((a) => a.setAttribute("aria-current", String(a.getAttribute("href") === "#" + e.target.id))); }), { rootMargin: "-20% 0px -70% 0px" });
  secs.forEach((s) => io.observe(s));
}
/* the stacked bars label their largest segment only when it fits, so they redraw with the timelines on resize */
function renderCharts() { hosts.forEach(([host, c]) => drawTimeline(host, c)); renderCommittees(); }
let lastW = innerWidth;
function onResize() { if (Math.abs(innerWidth - lastW) < 8) return; lastW = innerWidth; renderCharts(); if (xs.view === "graph") renderExplorer(); }

try {
  renderCase(); renderStart(); renderTiles(); renderBill(); renderSchematic(); renderDepartments(); renderRecords(); renderResidents(); renderMoney(); renderGuide(); renderCases(); renderFamily(); renderOneNutley(); renderCards(); renderNothing(); renderOurView(); renderAct(); renderExplorer(); renderWords(); setupTheme(); setupNav();
  renderCharts();
  let t; addEventListener("resize", () => { clearTimeout(t); t = setTimeout(onResize, 160); });
  addEventListener("hashchange", openFromHash);
  window.__ready = true;
} catch (err) { window.__error = String(err && err.stack || err); console.error(err); }
})();
