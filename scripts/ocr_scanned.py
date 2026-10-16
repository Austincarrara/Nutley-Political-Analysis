"""OCR the scanned PDFs in a cache so they can be searched like the others.

Usage: python3 -I ocr_scanned.py CACHE_DIR [WORKERS] [MAX_PAGES] [URL_LIST]

URL_LIST, if given, is a text file of URLs: only those scanned PDFs are read
(e.g. agendas and minutes, skipping engineering plan sets).

Finds index.json entries whose verdict is "scanned PDF (needs visual
review)", renders each page with pdftoppm (200 dpi) and reads it with
tesseract. The text replaces <key>.txt (pages separated by form feeds), the
verdict becomes "ok (OCR)" and the entry gets "ocr": true so later readers
know the text is machine-read from an image and may contain misreadings.
Needs poppler-utils and tesseract-ocr on PATH.
"""
import concurrent.futures as cf
import json
import os
import subprocess
import sys
import tempfile


def ocr(cache, key, max_pages):
    pdf = os.path.join(cache, key + ".bin")
    pages = []
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "200", "-gray", "-l", str(max_pages), pdf,
                        os.path.join(tmp, "p")], capture_output=True, timeout=600)
        for name in sorted(os.listdir(tmp)):
            out = subprocess.run(["tesseract", os.path.join(tmp, name), "-", "--psm", "3"],
                                 capture_output=True, text=True, timeout=300).stdout
            pages.append(" ".join(out.split()))
    return "\f".join(pages)


def save(index, path):
    """Write atomically: other tools read this index while OCR runs."""
    tmp = path + ".tmp"
    json.dump(index, open(tmp, "w"), indent=1)
    os.replace(tmp, path)


def main():
    cache = sys.argv[1]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    max_pages = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    path = os.path.join(cache, "index.json")
    index = json.load(open(path))
    only = set(open(sys.argv[4]).read().split()) if len(sys.argv) > 4 else None
    todo = [e for e in index.values() if str(e.get("verdict", "")).startswith("scanned")
            and (only is None or e["url"] in only)]
    print(f"{len(todo)} scanned PDFs to read", flush=True)
    with cf.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(ocr, cache, e["key"], max_pages): e for e in todo}
        for n, fut in enumerate(cf.as_completed(futures), 1):
            e = futures[fut]
            try:
                text = fut.result()
            except Exception as exc:
                print(f"failed {e['url']}: {exc}", flush=True)
                continue
            with open(os.path.join(cache, e["key"] + ".txt"), "w") as f:
                f.write(text)
            e.update(text_len=len(text), ocr=True,
                     verdict="ok (OCR)" if len(text) > 200 else "scanned PDF (OCR found no text)")
            if n % 10 == 0:
                print(f"{n}/{len(todo)} read", flush=True)
                save(index, path)
    save(index, path)


if __name__ == "__main__":
    main()
