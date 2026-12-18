"""Build the static catalogue site and its open-data exports.

Reads the curated course list (``catalog.py``) and recommendations (``recs.py``),
renders ``index.html`` from ``template.html`` and writes CSV, JSON and (if
openpyxl is installed) XLSX exports to ``data/``. Re-running is idempotent:
all outputs are fully regenerated.

Usage
-----
    python scripts/build.py

Environment variables
---------------------
REPO_URL
    Public repository URL used for the "suggest a change" link.
CHECKED_ON
    ISO 8601 date (YYYY-MM-DD) of the last link and price check.
"""

from __future__ import annotations

import csv
import html
import json
import logging
import os
import sys
from datetime import date
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
DATA = ROOT / "data"
sys.path.insert(0, str(SCRIPTS))

from catalog import COLUMNS, ROWS  # noqa: E402
from recs import GROUPS, NOTES, PATH, TOP10  # noqa: E402

log = logging.getLogger("build")

REPO_URL = os.environ.get("REPO_URL", "https://github.com/TPiparKAUR/kaur-oppekataloog")
CHECKED_ON = date.fromisoformat(os.environ.get("CHECKED_ON", "2026-09-25"))
KEYS = ["id", "name", "url", "org", "lang", "aud", "topic", "vol", "fmt", "desc", "note"]
TOPICS = [
    "TI ja Copilot", "Excel ja Office", "Tableau", "Andmeanalüüs", "Andmehaldus ja andmekirjaoskus",
    "Küberturvalisus", "Digioskused", "Programmeerimine", "Automatiseerimine", "Pilvetehnoloogiad",
]
# Must match the audience filter buttons in template.html
AUDIENCES = ["Tavakasutaja", "Edasijõudnu", "Andmeanalüütik", "Arendaja"]
XLSX_NAME = "KAUR_tasuta_koolituste_kataloog.xlsx"

# Unicode ranges as published by Fontsource for the latin / latin-ext subsets.
LATIN = ("U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,"
         "U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD")
LATIN_EXT = ("U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,"
             "U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF")

FOOTER_CSS = (
    "footer{margin-top:40px;padding-top:16px;border-top:1px solid var(--line);display:grid;gap:6px;"
    "font-size:13px;color:var(--muted)}"
)


def font_faces() -> str:
    """Return @font-face rules for the self-hosted fonts (no third-party font requests)."""
    faces = [("Public Sans", "public-sans", w) for w in (400, 500, 600, 700)]
    faces.append(("JetBrains Mono", "jetbrains-mono", 500))
    rules = []
    for family, slug, weight in faces:
        for subset, rng in (("latin", LATIN), ("latin-ext", LATIN_EXT)):
            rules.append(
                f'@font-face{{font-family:"{family}";font-style:normal;font-weight:{weight};'
                f"font-display:swap;src:url(assets/fonts/{slug}-{subset}-{weight}-normal.woff2) "
                f'format("woff2");unicode-range:{rng}}}'
            )
    return "\n".join(rules)


def items() -> list[dict[str, object]]:
    """Return catalogue rows as dicts, with an ``et`` flag for Estonian-language content."""
    rows: list[dict[str, object]] = []
    for r in ROWS:
        d: dict[str, object] = dict(zip(KEYS, r, strict=True))
        d["et"] = str(d["lang"]).startswith("ET")
        rows.append(d)
    return rows


def validate(rows: list[dict[str, object]]) -> None:
    """Fail fast on bad catalogue rows or recommendations pointing to unknown IDs.

    A topic or audience missing from the filters would silently hide the course from them.
    """
    ids = {str(r["id"]) for r in rows}
    if len(ids) != len(rows):
        raise ValueError("Duplicate course IDs in catalog.py")
    for r in rows:
        if r["topic"] not in TOPICS:
            raise ValueError(f"{r['id']}: unknown topic {r['topic']!r} (add it to TOPICS in build.py)")
        unknown = set(str(r["aud"]).split(", ")) - set(AUDIENCES)
        if unknown:
            raise ValueError(f"{r['id']}: unknown audience {sorted(unknown)} (see AUDIENCES in build.py)")
        if not str(r["url"]).startswith("https://"):
            raise ValueError(f"{r['id']}: URL must use https: {r['url']!r}")
    refs = ([i for i, _ in TOP10] + [x for g in GROUPS.values() for x in g["ids"]]
            + [x for p in PATH for x in p[4]])
    missing = sorted(set(refs) - ids)
    if missing:
        raise ValueError(f"recs.py references unknown IDs: {missing}")


def _replace_once(text: str, old: str, new: str) -> str:
    if old not in text:
        raise ValueError(f"template.html: expected snippet not found: {old[:60]!r}")
    return text.replace(old, new, 1)


def render_page(rows: list[dict[str, object]]) -> str:
    """Render the complete standalone HTML document."""
    tpl = (SCRIPTS / "template.html").read_text(encoding="utf-8")
    head, sep, body = tpl.partition("<style>\n")
    if not sep:
        raise ValueError("template.html: <style> block not found")
    title = head.split("\n", 1)[0]  # the <title> line; Google Fonts links are dropped

    body = _replace_once(body, "Keskkonnaagentuur · koolitused", "Keskkonnaagentuur · avatud õppekataloog")
    body = _replace_once(
        body,
        "Valik tasuta kursusi, videoid ja õpiteid kõigile töötajatele.",
        "Keskkonnaagentuuri töötajatele koostatud valik tasuta kursusi, videoid ja õpiteid. "
        "Sobib ka teistele avaliku sektori asutustele.",
    )
    footer = (
        "\n<footer>\n"
        f'  <div><b>Andmed:</b> <a href="data/koolitused.csv">CSV</a> · '
        f'<a href="data/koolitused.json">JSON</a> · <a href="data/{XLSX_NAME}">Excel</a></div>\n'
        f"  <div>Viimati kontrollitud {CHECKED_ON:%d.%m.%Y}. Kursused kuuluvad nende korraldajatele; "
        "tasu- ja registreerimistingimused võivad muutuda.</div>\n"
        f'  <div>Leidsid katkise lingi või hea kursuse? <a href="{REPO_URL}/issues" target="_blank" '
        'rel="noopener">Tee ettepanek</a>.</div>\n'
        "</footer>\n"
    )
    body = _replace_once(body, "\n</div>\n\n<script>", footer + "</div>\n\n<script>")

    data = {
        "items": rows,
        "top": [{"id": i, "why": w} for i, w in TOP10],
        "groups": [{"name": g, **d} for g, d in GROUPS.items()],
        "path": [{"lvl": a, "vol": b, "who": c, "goal": d, "ids": e} for a, b, c, d, e in PATH],
        "notes": [{"k": k, "v": v} for k, v in NOTES],
    }
    n_et = sum(1 for r in rows if r["et"])
    # Escape "</" so no text field can close the inline <script> early
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    body = (body.replace("__DATA__", payload)
            .replace("__N__", str(len(rows))).replace("__NET__", str(n_et))
            .replace("__NTOPICS__", str(len(TOPICS))).replace("__CHECKED__", f"{CHECKED_ON:%d.%m.%Y}")
            .replace("__TOPICS__", "".join(f"<option>{html.escape(t)}</option>" for t in TOPICS)))
    desc = html.escape(
        f"{len(rows)} tasuta kursust tehisaru, andmete, küberturvalisuse ja digioskuste kohta, "
        f"neist {n_et} eesti keeles. Top 10, rollipõhised soovitused ja õpitee."
    )
    return (
        "<!doctype html>\n<html lang=\"et\">\n<head>\n<meta charset=\"utf-8\">\n"
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        f"{title}\n"
        f'<meta name="description" content="{desc}">\n'
        '<meta property="og:title" content="KAURi õppekataloog">\n'
        f'<meta property="og:description" content="{desc}">\n'
        '<meta property="og:type" content="website">\n'
        f"<style>\n{font_faces()}\n{FOOTER_CSS}\n{body}\n</body>\n</html>\n"
    ).replace("</style>\n", "</style>\n</head>\n<body>\n", 1)


def write_exports(rows: list[dict[str, object]]) -> None:
    """Write CSV (UTF-8 with BOM so Excel detects the encoding), JSON and XLSX exports."""
    DATA.mkdir(exist_ok=True)
    with (DATA / "koolitused.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow([*COLUMNS, "Kontrollitud"])
        writer.writerows([*r, CHECKED_ON.isoformat()] for r in ROWS)
    meta = {"title": "KAURi õppekataloog", "checked_on": CHECKED_ON.isoformat(),
            "count": len(rows), "items": rows}
    (DATA / "koolitused.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n",
                                          encoding="utf-8")
    try:
        from xlsx_export import write_xlsx
    except ImportError as exc:  # openpyxl is optional
        log.warning("XLSX export skipped (%s)", exc)
        return
    write_xlsx(DATA / XLSX_NAME, CHECKED_ON)


def build() -> None:
    """Regenerate index.html and data exports."""
    rows = items()
    validate(rows)
    (ROOT / "index.html").write_text(render_page(rows), encoding="utf-8")
    write_exports(rows)
    log.info("Built index.html and data/ with %d courses", len(rows))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    build()
