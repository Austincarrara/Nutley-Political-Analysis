"""Fetch every cited source URL into a local cache and extract its text.

Usage: python3 fetch_sources.py URLS_TXT CACHE_DIR

Writes CACHE_DIR/<sha1>.bin (raw body), CACHE_DIR/<sha1>.txt (extracted
text; PDF pages separated by form feeds) and CACHE_DIR/index.json with one
entry per URL: HTTP status, final URL, content type, size, document kind,
text length and a verdict on whether the link holds a usable document.
"""
import concurrent.futures as cf
import hashlib
import html
import io
import json
import os
import re
import sys

import requests

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
MAX_BYTES = 80 * 1024 * 1024
# Longer PDFs (tax maps, full budgets) are cut off here; NUTLEY_MAX_PDF_PAGES
# lowers it for bulk runs over plan sets, where only the cover pages matter.
MAX_PDF_PAGES = int(os.environ.get("NUTLEY_MAX_PDF_PAGES", "400"))
NOT_FOUND_PATTERNS = re.compile(
    r"page (?:not|cannot be) found|404 (?:error|not found)|file not found|"
    r"the requested url was not found|no longer available|access denied",
    re.I)


def html_to_text(raw):
    t = raw.decode("utf-8", "replace")
    t = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1>", " ", t)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    return " ".join(html.unescape(t).split())


def pdf_to_text(raw):
    """Extract page texts with poppler's pdftotext when installed (much faster
    on large drawings), otherwise with pypdf."""
    import shutil
    import subprocess
    import tempfile
    if shutil.which("pdftotext") and shutil.which("pdfinfo"):
        with tempfile.NamedTemporaryFile(suffix=".pdf") as tmp:
            tmp.write(raw)
            tmp.flush()
            info = subprocess.run(["pdfinfo", tmp.name], capture_output=True, text=True, timeout=60).stdout
            m = re.search(r"Pages:\s+(\d+)", info)
            if m:
                out = subprocess.run(["pdftotext", "-l", str(MAX_PDF_PAGES), tmp.name, "-"],
                                     capture_output=True, text=True, timeout=300).stdout
                pages = [" ".join(p.split()) for p in out.split("\f")]
                if pages and not pages[-1]:
                    pages.pop()
                return "\f".join(pages), int(m.group(1))
    from pypdf import PdfReader
    reader = PdfReader(io.BytesIO(raw))
    pages = []
    for page in reader.pages[:MAX_PDF_PAGES]:
        try:
            pages.append(" ".join((page.extract_text() or "").split()))
        except Exception:  # damaged page streams are common in scans
            pages.append("")
    return "\f".join(pages), len(reader.pages)


def classify(entry, raw, text):
    if entry["status"] != 200:
        return f"broken (HTTP {entry['status']})"
    if entry["kind"] == "pdf":
        if entry.get("pdf_error"):
            return "broken (unreadable PDF)"
        if entry.get("skipped"):
            return "not text-searched (very large PDF)"
        if entry["text_len"] < 40 * max(entry.get("pages", 1), 1):
            return "scanned PDF (needs visual review)"
        return "ok"
    if "accounts.google.com" in entry["final_url"] or "docs.google.com" in entry["url"]:
        return "private Google file (researcher's own sheet)"
    if entry["kind"] == "html":
        if entry["size"] < 2000 or entry["text_len"] < 200:
            return "placeholder (no document content)"
        title = re.search(rb"(?is)<title[^>]*>(.*?)</title>", raw)
        head = (title.group(1).decode("utf-8", "replace") if title else "") + " " + text[:400]
        if NOT_FOUND_PATTERNS.search(head):
            return "broken (not-found page)"
        return "ok"
    return "ok" if entry["size"] > 0 else "placeholder (empty)"


def fetch(url, cache):
    key = hashlib.sha1(url.encode()).hexdigest()
    entry = {"url": url, "key": key}
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=60,
                         allow_redirects=True, stream=True)
        raw = b""
        for chunk in r.iter_content(1 << 16):
            raw += chunk
            if len(raw) > MAX_BYTES:
                break
        entry.update(status=r.status_code, final_url=r.url,
                     content_type=r.headers.get("content-type", ""), size=len(raw))
    except Exception as exc:  # network errors are recorded, not fatal
        entry.update(status=0, final_url=url, content_type="", size=0,
                     kind="none", text_len=0, verdict=f"broken ({type(exc).__name__})")
        return entry
    with open(os.path.join(cache, key + ".bin"), "wb") as f:
        f.write(raw)
    is_pdf = raw[:5] == b"%PDF-"
    entry["kind"] = "pdf" if is_pdf else ("html" if b"<html" in raw[:4000].lower() or "html" in entry["content_type"] else "other")
    text = ""
    try:
        if is_pdf and len(raw) > 25 * 1024 * 1024:
            entry["skipped"] = True  # e.g. 30 MB tax-map drawings: no searchable text worth the time
        elif is_pdf:
            text, entry["pages"] = pdf_to_text(raw)
        elif entry["kind"] == "html":
            text = html_to_text(raw)
        else:
            text = raw.decode("utf-8", "replace")
    except Exception as exc:
        entry["pdf_error"] = f"{type(exc).__name__}: {exc}"[:200]
    entry["text_len"] = len(text)
    with open(os.path.join(cache, key + ".txt"), "w") as f:
        f.write(text)
    entry["verdict"] = classify(entry, raw, text)
    return entry


def main():
    urls_file, cache = sys.argv[1], sys.argv[2]
    os.makedirs(cache, exist_ok=True)
    urls = [u.strip() for u in open(urls_file) if u.strip()]
    index_path = os.path.join(cache, "index.json")
    done = json.load(open(index_path)) if os.path.exists(index_path) else {}
    todo = [u for u in urls if u not in done]
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(fetch, u, cache) for u in todo]
        for n, fut in enumerate(cf.as_completed(futures), 1):
            entry = fut.result()
            done[entry["url"]] = entry
            if n % 25 == 0:
                print(f"{n}/{len(todo)} fetched", flush=True)
                json.dump(done, open(index_path, "w"), indent=1)
    json.dump(done, open(index_path, "w"), indent=1)
    verdicts = {}
    for e in done.values():
        verdicts[e["verdict"]] = verdicts.get(e["verdict"], 0) + 1
    for v, n in sorted(verdicts.items(), key=lambda x: -x[1]):
        print(f"{n:4}  {v}")


if __name__ == "__main__":
    main()
