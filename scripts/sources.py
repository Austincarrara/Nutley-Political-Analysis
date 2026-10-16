"""Loaders for the investigation's source files (paths are passed in; the
files themselves are not kept in this repository)."""
import re


def load_sheet(xlsx_path):
    """Return the 550-record spreadsheet as a list of dicts keyed by header,
    with an integer 'id' added (the sheet stores '1.0' or '#550')."""
    import openpyxl
    ws = openpyxl.load_workbook(xlsx_path, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    header = [str(h).strip() for h in rows[0]]
    records = []
    for row in rows[1:]:
        rec = {h: ("" if v is None else str(v).strip()) for h, v in zip(header, row)}
        rec["id"] = int(float(re.sub(r"[^0-9.]", "", rec["Record #"])))
        records.append(rec)
    return records


def load_word_records(docx_path):
    """Return {record_id: (primary_entity, row_text)} for every numbered
    record row in the Master Knowledge Document's tables."""
    import docx
    doc = docx.Document(docx_path)
    out = {}
    for table in doc.tables:
        for row in table.rows[1:]:
            cells, seen = [], set()
            for cell in row.cells:
                if id(cell._tc) in seen:
                    continue
                seen.add(id(cell._tc))
                cells.append(" ".join(cell.text.split()))
            m = re.match(r"#?\s*(\d{1,3})\b", cells[0]) if cells else None
            if m and 1 <= int(m.group(1)) <= 550:
                # Early tables merge ID and category in the first cell; later
                # ones give the category its own column.
                primary = cells[2] if re.fullmatch(r"#?\s*\d{1,3}", cells[0]) else cells[1]
                out.setdefault(int(m.group(1)), (primary, " | ".join(cells)))
    return out


STOP = {"the", "and", "for", "with", "from", "that", "this", "nutley", "township",
        "board", "commissioner", "commissioners", "appointed", "elected", "department",
        "dept", "record", "source", "primary", "secondary"}


def tokens(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 2 and w not in STOP}
