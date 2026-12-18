"""Excel export of the catalogue (requires openpyxl)."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from catalog import COLUMNS, ROWS
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.worksheet.worksheet import Worksheet
from recs import GROUPS, NOTES, PATH, TOP10

FONT = "Arial"
HDR = Font(name=FONT, bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="2E5E4E")
BASE = Font(name=FONT, size=10)
LINK = Font(name=FONT, size=10, color="0563C1", underline="single")
WRAP = Alignment(wrap_text=True, vertical="top")
BY_ID = {r[0]: r for r in ROWS}


def _header(ws: Worksheet, cols: list[str], widths: list[int]) -> None:
    for i, (c, w) in enumerate(zip(cols, widths, strict=True), 1):
        cell = ws.cell(row=1, column=i, value=c)
        cell.font, cell.fill, cell.alignment = HDR, FILL, WRAP
        ws.column_dimensions[cell.column_letter].width = w
    ws.freeze_panes = "A2"


def _put(ws: Worksheet, r: int, c: int, v: str, is_link: bool = False) -> None:
    cell = ws.cell(row=r, column=c, value=v or None)
    cell.alignment = WRAP
    if is_link and v:
        cell.hyperlink, cell.font = v, LINK
    else:
        cell.font = BASE


def _courses(ws: Worksheet, start: int, ids: list[str], extra: list[str] | None = None) -> int:
    r = start
    for k, cid in enumerate(ids):
        c = BY_ID[cid]
        for j, v in enumerate([cid, c[1], c[2], c[4], c[7], extra[k] if extra else c[9]], 1):
            _put(ws, r, j, v, is_link=(j == 3))
        r += 1
    return r


def write_xlsx(path: Path, checked_on: date) -> None:
    """Write the workbook: Kataloog, Top 10, Sihtrühmad, Õpitee, Märkused."""
    wb = Workbook()
    ws = wb.active
    assert ws is not None
    ws.title = "Kataloog"
    cols = [*COLUMNS, "Kontrollitud"]
    _header(ws, cols, [8, 42, 40, 28, 16, 24, 22, 20, 22, 55, 45, 12])
    for i, row in enumerate(ROWS, 2):
        for j, v in enumerate([*row, checked_on.isoformat()], 1):
            _put(ws, i, j, v, is_link=(j == 3))
    table = Table(displayName="Koolituskataloog", ref=f"A1:{ws.cell(row=len(ROWS) + 1, column=len(cols)).coordinate}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleLight9", showRowStripes=True)
    ws.add_table(table)

    short = ["ID", "Kursuse nimi", "Link", "Keel", "Maht"]
    widths = [8, 45, 45, 16, 22, 60]
    ws = wb.create_sheet("Top 10")
    _header(ws, [*short, "Miks"], widths)
    _courses(ws, 2, [i for i, _ in TOP10], [w for _, w in TOP10])

    ws = wb.create_sheet("Sihtrühmad")
    _header(ws, [*short, "Lühikirjeldus"], widths)
    r = 2
    for name, g in GROUPS.items():
        ws.cell(row=r, column=1, value=name).font = Font(name=FONT, bold=True, size=12)
        r += 1
        _put(ws, r, 1, g["kellele"])
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        r = _courses(ws, r + 1, g["ids"])
        _put(ws, r, 1, g["lisa"])
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        r += 2

    ws = wb.create_sheet("Õpitee")
    _header(ws, ["Tase", "Maht", "Kellele", "Eesmärk", "Kursused (ID ja nimi)"], [26, 14, 26, 50, 80])
    for i, (lvl, vol, who, goal, ids) in enumerate(PATH, 2):
        joined = "\n".join(f"{x} – {BY_ID[x][1]}" for x in ids)
        for j, v in enumerate([lvl, vol, who, goal, joined], 1):
            _put(ws, i, j, v)

    ws = wb.create_sheet("Märkused")
    _header(ws, ["Teema", "Märkus"], [24, 120])
    for i, (k, v) in enumerate(NOTES, 2):
        _put(ws, i, 1, k)
        _put(ws, i, 2, v.replace("__CHECKED__", f"{checked_on:%d.%m.%Y}"))

    wb.save(path)
