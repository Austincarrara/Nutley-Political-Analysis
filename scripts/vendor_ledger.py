"""Merge payee-name variants in the bill lists and classify payees.

Reads research/vendor_totals.csv (made by parse_actions.py from the Township's bill lists) and writes
research/vendor-ledger.csv: one row per merged payee with totals by year, department mix, a payee
category, and whether the money is a pass-through (school/county taxes, pensions, debt service, payroll
accounts) rather than payment to a supplier.

The categories are keyword guesses from the payee's name and are labelled as such; they are there to
let readers filter, not to assert what the business does.

Payees that look like private individuals (retiree reimbursements, stipends, refunds) are not named in
the output unless the same name appears on the staff roster or in a contract-award title; they are kept
as "individual payee N" so totals still add up.
"""
import csv, re, sys, collections, hashlib

ABBR = {"GEN": "GENERAL", "GNRL": "GENERAL", "CONST": "CONSTRUCTION", "CONTR": "CONTRACTING", "CONTRACT": "CONTRACTING",
        "ASSOC": "ASSOCIATES", "ASSN": "ASSOCIATION", "SRV": "SERVICE", "SERVICES": "SERVICE", "SERVICE": "SERVICE",
        "INS": "INSURANCE", "SYS": "SYSTEM", "SYSTEMS": "SYSTEM", "DEPT": "DEPARTMENT", "CTY": "COUNTY"}
DROP = {"INC", "LLC", "LLP", "CORP", "CORPORATION", "CO", "COMPANY", "LTD", "PC", "THE", "OF", "AND", "&", "INCORPORATED", "LP"}

PASS = [
    (r"TREASURER OF SCHOOL MONEY", "school tax levy"),
    (r"^COUNTY OF ESSEX NEW JERSEY$|^COUNTY OF ESSEX$", "county tax levy"),
    (r"NJSHBP|SHBP|DELTA DENTAL|HORIZON|AMERIHEALTH", "employee health and dental benefits"),
    (r"POLICE & FIRE RETIRE|PUBLIC EMPLOYEES RET|POLICE & FIREMEN|DIV PENSIONS|DEPT OF TREASURY DIV", "pension systems"),
    (r"^CEDE|JPMORGAN|TD BANK|US BANK TRUST|BANK OF NEW YORK|EVOLVE BANK|^BANK ", "debt service / banking"),
    (r"T N PAYROLL|T N UNEMPLOYMENT|T N SPECIAL TRUST|T N CURRENT FUND|NJ UNEMPLOYMENT", "payroll / trust accounts"),
    (r"SUBURBAN METRO J", "insurance fund (JIF)"),
    (r"TAX LIEN|ACTLIEN|TAX AUCTION|TRYSTONE|FNA DZ|RAM TAX|CITIZEN TAX|CAPITAL ASSETS|CUST FOR|CUST BV|TAX SALE", "tax-sale / lien redemptions"),
    (r"P S E & G|PSE&G|^PSE G|NATIONAL FUEL OIL|VERIZON|AT&T|OPTIMUM|COMCAST|CITY OF NEWARK WATER|PASSAIC VALLEY WATER|NORTH JERSEY DIST|PASSAIC VALLEY SEWERAGE|ESSEX (COUNTY|CTY|CNTY) UTIL|NEW JERSEY AMERICAN WATER", "utilities / authorities"),
    (r"^NUTLEY (FREE PUBLIC LIBRARY|BOARD OF EDUCATION)|TOWNSHIP OF (BLOOMFIELD|BELLEVILLE|CLIFTON|MONTCLAIR)|^N ?J DEPT|^NEW JERSEY (DEPT|DEPARTMENT)|TREASURER,? STATE|STATE OF N", "other government"),
]
CAT = [
    (r"\b(ESQ|LAW OFFICE|LAW FIRM|SCARINCI|INGLESINO|O ?TOOLE SCRIVO|GENOVA|CHASAN|PIRO ZINNA|ANTONELLI KANTOR|GACCIONE|BRUNO)\b|ATTORNEY|COUNSEL", "legal"),
    (r"PENNONI|NEGLIA|ENGINEER|DMR|ARCHITECT|DASSA HAINES|PLANNING|RICCI|ASSOCIATES|SURVEY|SPATIAL DATA|VIRIDIAN|BENECKE|NISIVOCCIA|AUDIT|APPRAISAL|CONSULT|MILLENNIUM|EDMUNDS|CASCIANO|PMC", "professional / consulting"),
    (r"CONSTRUCTION|CONTRACTING|PAVING|ROOFING|MECHANICAL|ELECTRIC|CONTRACTOR|GENERAL CONTR|DEMOLITION|EXCAVAT|(?<!B )MASON|PLUMB|HVAC|ATHLETIC|SPORTS|COURTS|TURF|FIELDS|MONTANA|GARGIULO|GRANADA|GREYMORR|EFFECT LAKE|ZUCCARO|KEYSTONE|A J M|AJM|LANDTEK|BERMS|CARAVELLA|ELEVATOR|OVERHEAD DOOR|LIGHTING", "construction / facilities"),
    (r"FORD|CHEVROLET|DODGE|KENWORTH|TRUCK|EMERGENCY VEHICLES|MOTOR|AUTO|TIRE|FOLEY|BOBCAT|EQUIPMENT|SANITATION EQUIPMENT|NIELSEN|KOCH|BEYER|DITSCHMAN", "vehicles / equipment"),
    (r"RUBBISH|RECYCLING|WASTE|TILCON|ASPHALT|SALT|CONCRETE|STONE|AGGREGATE|HAULING|SWEEP", "waste / materials"),
    (r"COMPUTER|CDW|SHI INTERNATIONAL|TECHNOLOG|SOFTWARE|DATA|GOVTECH|MOTOROLA|MOBILE TECH|IPS GROUP|HUNTER|TYLER|SYSTEMS|COMMUNICATION", "IT / communications"),
    (r"INSURANCE|SURETY|FLOOD|JIF", "insurance"),
    (r"UNIFORM|TURNOUT|TURN OUT|FIRE & SAFETY|SAFETY|STAPLES|MASON|AMAZON|HOME DEPOT|GRAINGER|OFFICE|PAPER|SUPPLY|SUPPLIES", "supplies"),
    (r"PUBLISHING|NEWS|MEDIA|PRINT|ADVERTIS", "publishing / advertising"),
    (r"BOOSTER|FAMILY SERVICE|CLUB|ASSOC(IATION)?$|FOUNDATION|ARC OF|SENIOR|FIREWORKS|RECREATION|ENTERTAINMENT|PARTY", "nonprofit / events / recreation"),
]


# Same business under two spellings, where the evidence is in the Township's own documents:
# Inglesino Taylor shares the 600 Parsippany Road, Suite 204 address with Inglesino, Webster, Wyciskala & Taylor (Mar 3, 2026 notice and 2021 resolutions);
# "Preferred Outdoor Experience, L.L.C. (Geese Chasers)" is named in Res. 45-21; the rest are truncations of the same name in the bill lists.
ALIAS = {
    "INGLESINO TAYLOR": "INGLESINO WEBSTER WYCISKALA",
    "ANTONELLI KANTOR RIVERA": "ANTONELLI KANTOR P C",
    "CIFELLI & SON GEN CONTRACT": "CIFELLI & SON GENERAL CONTRACT",
    "CIFELLI&SON GNRL CONTRACT": "CIFELLI & SON GENERAL CONTRACT",
    "CIFELLI & SON GEN CONST": "CIFELLI & SON GENERAL CONTRACT",
    "LAW FIRM OF PIRO ZINNA CIFELLI": "LAW FIRM OF PIRO ZINNA",
    "GEESE CHASERS NORTH JERSEY": "GEESE CHASERS NEW JERSEY",
    "PREFERRED OUTDOOREXPERIENCELLC": "GEESE CHASERS NEW JERSEY",
    "WRIGHT NATIONAL FLOOD INS": "WRIGHT NATIONAL FLOOD",
    "CORONIS HEALTH RCM I": "CORONIS HEALTH RCM",
    "INTEGRITY RECYCLING & WASTEINC": "INTEGRITY RECYCLING & WASTE",
    "INTEGRITY RECYCLING & WASTE IN": "INTEGRITY RECYCLING & WASTE",
    "FRANKLIN CENTRAL COMM": "FRANKLIN CENTRAL COMMUNICATION",
    "CAMBRIDGE HEIGHTS AT NUTLEY IN": "CAMBRIDGE HEIGHTS AT NUTLEY",
}


def norm_tokens(v):
    s = re.sub(r"[^A-Z0-9& ]", " ", v.upper().replace("&", " & "))
    toks = []
    for t in s.split():
        t = ABBR.get(t, t)
        if t in DROP:
            continue
        toks.append(t)
    return toks


BIZ = re.compile(r"\b(ASSOCIATES?|ASSOC|ARCHITECTS?|ENGINEERS?|ENGINEERING|PLANNING|STRATEGIES|CONSULTING|CONSULTANTS?|ELEVATOR|MECHANICAL|ELECTRIC(AL)?|CONSTRUCTION|CONTRACTING|CONTRACTORS?|PAVING|ROOFING|SPORTS?|ATHLETICS?|DESIGN(ING)?|TOWING|SOLUTIONS?|TECH(NOLOGY|NOLOGIES)?|COMPUTERS?|INTERNATIONAL|INCORPORATED|INDUSTRIES|EQUIPMENT|EQUIP|FORD|CHEVROLET|TRUCKS?|TRACTOR|GRAPHICS|PRINT(ING)?|SIGNS?|FENCE|FLOORS?|ENTERTAINMENT|PRODUCTIONS?|PROMOTIONS|UNIFORMS?|HOLDINGS?|INVESTORS|INVESTMENTS|MANAGEMENT|INSURANCE|LAW|LLC|INC|CORP|CORPORATION|CO|COMPANIES|COMPANY|MEDICAL|ENTERPRISES?|SERVICES?|SYSTEMS?|FUND|BANK|TRUST|REALTY|PROPERTIES|PARTNERS|GROUP|SUPPLY|SUPPLIES|RECYCLING|CENTER|PEST|CONTROL|PLUMBING|HEATING|RESTORATION|SALES|RENTAL|RENTALS|FIREWORKS|HYDRAULIC|WORKS|FABRICATING|STEEL|IRON|SAND|GRAVEL|PRODUCTS|PROD|WORLDWIDE|UNIVERSITY|COLLEGE|COMMUNITY|FEDERAL|CREDIT|UNION|PUBLISHING|MEDIA|FOUNDATION|ASSOCIATION|BUREAU|COUNCIL|AUTHORITY|DEPARTMENT|CLUB|SCHOOL|PSYCHOLOGY|INSTITUTE|INST|AFFAIRS|ESQUIRES?|ESQ|P C|PC|LLP|RATINGS|GLOBAL|MUNICIPAL|TRADING|FITNESS|WELLNESS|TRAFFIC|PARKING|CONCEPTS|CAR WASH|WASH|FLORIST|HOUSE|PARTY|PIZZERIA|OIL|ENERGY|HARLEY|DAVIDSON|BATTERY|COMMUNICATION|COMMUNICATIONS|CLEAR|TENNIS|TOOLBOX|COLOR|CONNECT|NUTLEY|LIBRARY|PRESS|MASTER|MATERIAL|MATERIALS|MATS?|LOGO|HOSE|SAFE|WATER|NEW|JERSEY|NJ|BROTHERS|PAINTS|PAINTING|AUTO|BODY|TRANSMISSION|SONS?|COMM|LANDSCAPING|TREE|TREES|LUMBER|DOORS?|GLASS|PLUMBING|HVAC|CLEANING|ROOFING|MASONRY|MASON|OIL|SALT)\b""")


NAMES = set("""JOHN JOSEPH MICHAEL ROBERT WILLIAM JAMES DAVID RICHARD THOMAS CHARLES ANTHONY FRANK GEORGE PETER PAUL MARK STEVEN STEPHEN KEVIN BRIAN EDWARD RONALD DONALD GARY LOUIS SALVATORE VINCENT NICHOLAS DOMINIC DOMINICK DOMENICK ANGELO CARMINE CARMEN RALPH WALTER HENRY FRED FREDERICK KARL CARL LUTHER LEONARDO LEONARD DANIEL MARY LINDA PATRICIA BARBARA ELIZABETH JENNIFER SUSAN MARGARET DOROTHY LISA NANCY KAREN BETTY HELEN SANDRA DONNA CAROL RUTH SHARON MICHELLE LAURA SARAH KIMBERLY DEBORAH JESSICA SHIRLEY CYNTHIA ANGELA MELISSA BRENDA AMY ANNA REBECCA VIRGINIA KATHLEEN PAMELA MARTHA DEBRA AMANDA STEPHANIE CAROLYN CHRISTINE MARIE JANET CATHERINE FRANCES ANN JOYCE DIANE ALICE JULIE HEATHER TERESA DORIS GLORIA EVELYN JEAN CHERYL MILDRED KATHERINE JOAN JUDITH ROSE JANICE KELLY NICOLE JUDY CHRISTINA KATHY THERESA BEVERLY DENISE TAMMY IRENE JANE LORI RACHEL MARILYN ANDREA KATHRYN LOUISE SARA ANNE JACQUELINE BONNIE JULIA LOIS TINA PHYLLIS NORMA PAULA DIANA LILLIAN EMILY ROBIN PEGGY RITA DAWN CONNIE FLORENCE TRACY EDNA ROSA CINDY GRACE WENDY VICTORIA EDITH KIM SHERRY SYLVIA JOSEPHINE SHEILA ELLEN ELAINE MARJORIE CHARLOTTE MONICA ESTHER PAULINE EMMA ANITA LESLIE CLARA LUCILLE JAMIE JOANNE ELEANOR VALERIE DANIELLE MEGAN SUZANNE MICHELE GAIL DARLENE VERONICA JILL ERIN GERALDINE LAUREN CATHY JOANN LORRAINE LYNN SALLY REGINA BEATRICE DOLORES BERNICE AUDREY ANNETTE JUNE SAMANTHA MARION DANA RENEE IDA VIVIAN ROBERTA HOLLY MELANIE LORETTA LAURIE KATIE KRISTEN KRISTIN SUE BETH JEANNE CARLA TARA ROSEMARY EILEEN TERRI LUCY NATALIE AGNES VERA MAUREEN COLLEEN ALLISON TAMARA GEORGIA CONSTANCE CLAUDIA MARCIA MARLENE HEIDI LYDIA VIOLET COURTNEY MARIAN STELLA CAROLINE DORA NORA NINA LEAH PENNY KAY PRISCILLA NAOMI CAROLE OLGA DIANNE LEONA JENNY SONIA MIRIAM TONI DAISY KRISTINA DEYANIRA ADRIANNA DAGNIJA LORETTA ANTONIO ALFONSO ALPHONSE GIUSEPPE GAETANO LUIGI VITO SAL RAFFAELE RAFAEL ROCCO GERARD GERALD ANDREW MARIO MARCO ARMAND ARMANDO AGOSTINO NORMAN MELVIN BARRY HAROLD ARTHUR ALBERT ERNEST RAYMOND ROY RUSSELL RANDY TODD SCOTT SEAN ERIC JEFFREY GREGORY TIMOTHY KENNETH LARRY JERRY DENNIS WAYNE TERRY DOUGLAS PHILIP PATRICK LAWRENCE JACK CRAIG ALAN BRUCE KEITH ROGER GLENN ADAM ISAAC JOEL JOSHUA JASON JEREMY JONATHAN JUSTIN BRANDON BENJAMIN SAMUEL NATHAN ZACHARY TYLER AARON DUSTIN HOWARD STANLEY EUGENE EARL CLARENCE LEROY LLOYD CHESTER MARTIN ALFRED ROLAND THEODORE TED RICKY FRANKLIN WILLIE HERBERT HARRY HARVEY LEE LESTER MORRIS MURRAY NEIL NEAL OSCAR OWEN PHILLIP RAUL REGINALD RENE RODNEY RUSSEL SIDNEY SPENCER STUART TONY VICTOR VINCE WARREN WESLEY ALEXANDER ALEX ALVIN AUSTIN BERNARD BERNARD BOB BILL BRAD BRENT BRETT BRYAN CARLOS CASEY CESAR CHAD CHRIS CHRISTOPHER CLIFFORD CLIFTON CODY COREY CURTIS DALE DAN DANNY DARRELL DARREN DEAN DEREK DIEGO DON DONNIE DOUG DREW DWAYNE ED EDDIE EDGAR EDUARDO ELLIOT ELMER EMIL ENRIQUE ERNIE FELIX FERNANDO FLOYD FRANCIS FRANCISCO GABRIEL GENE GENO GILBERT GILLES GRAHAM GRANT GUY HANK HECTOR HERMAN HUGH IAN IRVING IVAN JACOB JAKE JARED JASPER JAY JEFF JESSE JESUS JIM JIMMY JOE JOEY JON JORDAN JORGE JOSE JUAN JULIAN JULIO KARL KEN KENNY KERRY KIRK KURT KYLE LANCE LAWRENCE LEO LEON LEONARD LEWIS LIAM LINCOLN LONNIE LOREN LUCAS LUIS LUKE MALCOLM MANUEL MARC MARCUS MARIO MARSHALL MARVIN MATT MATTHEW MAURICE MAX MAXWELL MIGUEL MIKE MILTON MITCHELL MOSES NATE NELSON NICK NOAH NOEL OLIVER OMAR ORLANDO PABLO PEDRO PERRY PETE PHIL RALPH RAMON RANDALL RAY REX RICK RICO ROB ROBBIE RON RONNIE ROSS RUDY RYAN SAM SAMMY SAUL SERGIO SETH SHAWN SHELDON SIMON STAN STEVE SYLVESTER TAYLOR TERRENCE THEO TIM TOBY TOM TOMMY TRAVIS TREVOR TROY TYRONE VERNON VICTOR VIRGIL WADE WALLACE WARD WAYNE WES WILBUR WILL WILSON WINSTON ZACH SCOTT LAWRENCE MARIANNE MARYANN MARYANNE MARYELLEN KATHARINE KATHERINE BRIDGET CARMELA CONCETTA FILOMENA GIOVANNA GRAZIA LUCIA MARIA NICOLINA PASQUALE PHILOMENA ROSALIE ROSARIA ANTOINETTE ANTONETTE ASSUNTA CLEMENTINE CORINNE DOMINICA ELSIE ENRICA FRANCESCA GIANNA LILLIE LIDIA LINA LUISA MARGHERITA NICOLETTA PALMA PASQUALINA PIA SANTA TERESINA VINCENZA VIOLA YOLANDA WALTER STEVEN TREVOR HODGES BENJAMIN WOLF DAXUAN KIRAN SAVINO NATALE GAIL LUTHER LEONARDO PETER""".split())

PARTY = re.compile(r"^[A-Z]+ (&|AND) [A-Z]+ ")


def looks_individual(v):
    """True when the payee looks like a private person: a first name followed by one to three more name tokens, no business word."""
    u = re.sub(r"[^A-Z &\-']", " ", v.upper()).split()
    if not 2 <= len(u) <= 6 or re.search(r"\d", v):
        return False
    if BIZ.search(" ".join(u)):
        return False
    return u[0] in NAMES


def name_key(v):
    t = [x for x in re.sub(r"[^a-z ]", " ", v.lower()).split() if x not in {"jr", "sr", "ii", "iii", "iv"} and len(x) > 1]
    return (t[0] + " " + t[-1]) if len(t) >= 2 else ""


def main(src, out, awards=None, roster=None):
    rows = list(csv.DictReader(open(src, encoding="utf-8-sig")))
    for r in rows:
        r["raw_vendor"] = r["vendor"]
        r["vendor"] = ALIAS.get(r["vendor"], r["vendor"])
    years = ["2021", "2022", "2023", "2024", "2025", "2026"]
    depts = ["Public Affairs & Health", "Revenue & Finance", "Public Safety", "Public Works", "Parks & Public Property", "Water Utility"]
    award_pay = collections.defaultdict(list)
    if awards:
        for a in csv.DictReader(open(awards, encoding="utf-8")):
            for p in [x.strip() for x in a["ledger_payees"].split("|") if x.strip()]:
                award_pay[p].append(a)
    roster_keys = {}
    if roster:
        for r in csv.DictReader(open(roster, encoding="utf-8")):
            roster_keys.setdefault(r["name_key"], []).append(r)
    keyed = []
    for r in rows:
        keyed.append((r, norm_tokens(r["vendor"])))
    keyed.sort(key=lambda x: -float(x[0]["total"]))
    groups = []
    for r, toks in keyed:
        placed = False
        if toks:
            for g in groups:
                gt = g["toks"]
                if gt and gt[0] == toks[0]:
                    a, b = set(gt), set(toks)
                    j = len(a & b) / len(a | b)
                    if (j >= 0.75 and min(len(a), len(b)) >= 2) or ((a <= b or b <= a) and min(len(a), len(b)) >= 3):
                        g["members"].append(r); placed = True; break
        if not placed:
            groups.append({"toks": toks, "members": [r]})
    out_rows = []
    n_ind = 0
    for g in groups:
        ms = g["members"]
        name = ms[0]["vendor"]
        tot = sum(float(m["total"]) for m in ms)
        lines = sum(int(m["lines"]) for m in ms)
        by_year = {y: sum(float(m[y]) for m in ms) for y in years}
        by_dept = {d: sum(float(m[d]) for m in ms) for d in depts}
        first = min(m["first"] for m in ms); last = max(m["last"] for m in ms)
        pt = next((lab for pat, lab in PASS if any(re.search(pat, m["vendor"].upper()) for m in ms)), "")
        linked = [a for m in ms for a in award_pay.get(m["raw_vendor"], [])]
        shown, basis, rost = name, "", ""
        if pt:
            kind, basis = "pass-through", "name matches a pass-through pattern"
        elif linked:
            kind, basis = "supplier or service provider", "named in a contract-type agenda item"
        elif looks_individual(name):
            kind, basis = "individual payee", "two to four alphabetic tokens, no business word"
            nk = name_key(name)
            hit = roster_keys.get(nk, [])
            if hit:
                rost = "; ".join(sorted({f"{h['name']} ({h['title']}, {h['body'] or h['government']})" for h in hit}))[:300]
            else:
                n_ind += 1
                shown = f"(individual payee {n_ind:04d})"
        else:
            kind, basis = "supplier or service provider", "business word or not person-shaped"
        cat = next((lab for pat, lab in CAT if re.search(pat, name.upper())), "") if kind == "supplier or service provider" else ""
        variants = " | ".join(sorted({m["names_seen"] for m in ms}))[:300] if shown == name else ""
        out_rows.append({
            "payee": shown, "variants": variants, "total": f"{tot:.2f}", "lines": lines, "first": first, "last": last,
            **{f"y{y}": f"{by_year[y]:.2f}" for y in years},
            **{"dept_" + re.sub(r"[^a-z]+", "_", d.lower()).strip("_"): f"{by_dept[d]:.2f}" for d in depts},
            "top_department": max(by_dept, key=by_dept.get) if tot else "", "payee_kind": kind, "pass_through": pt,
            "category_guess": cat, "award_items": len(linked), "same_name_on_roster": rost, "class_basis": basis})
    out_rows.sort(key=lambda r: -float(r["total"]))
    cols = list(out_rows[0].keys())
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out_rows)
    k = collections.Counter(r["payee_kind"] for r in out_rows)
    print(len(rows), "payee names ->", len(out_rows), "merged payees;", dict(k))
    tot = collections.defaultdict(float)
    for r in out_rows:
        tot[r["payee_kind"]] += float(r["total"])
    print({a: round(b) for a, b in tot.items()})


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], a[2] if len(a) > 2 else None, a[3] if len(a) > 3 else None)
