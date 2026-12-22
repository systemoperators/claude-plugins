"""Reads an .xlsx, .csv or .tsv with Python's standard library alone: nothing to install, nothing sent anywhere.

load(path) gives a list of sheets; a sheet is its name and its cells by (row, column), both from 0. Formulas are
kept as text beside the value the file was saved with. Used by the scripts beside it, never run on its own.
"""
import csv
import io
import re
import zipfile
from collections import namedtuple
from datetime import datetime, timedelta
from xml.etree import ElementTree as ET

Cell = namedtuple("Cell", "value formula percent", defaults=(None, False))
Sheet = namedtuple("Sheet", "name cells")

MAX_UNPACKED = 500 * 1024 * 1024
MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
REF = re.compile(r"(?<![A-Za-z0-9_.])(\$?)([A-Za-z]{1,3})(\$?)([1-9][0-9]{0,6})(?![A-Za-z0-9_(])")
STRINGS = re.compile(r'("(?:[^"]|"")*"|\'(?:[^\']|\'\')*\'!)')


class Unreadable(Exception):
    """a file this cannot read, said in a sentence a person understands"""


def col_name(c):
    out = ""
    c += 1
    while c:
        c, rest = divmod(c - 1, 26)
        out = chr(65 + rest) + out
    return out


def col_index(letters):
    n = 0
    for ch in letters.upper():
        n = n * 26 + ord(ch) - 64
    return n - 1


def a1(r, c):
    return f"{col_name(c)}{r + 1}"


def outside_strings(formula, change):
    """change() on the parts of a formula that are neither quoted text nor a quoted sheet name"""
    return "".join(p if i % 2 else change(p) for i, p in enumerate(STRINGS.split(formula)))


def shift(formula, dr, dc):
    """the formula as Excel copies it dr rows down and dc columns right; None when it would leave the sheet"""
    off = []

    def one(m):
        c = col_index(m[2]) + (0 if m[1] else dc)
        r = int(m[4]) - 1 + (0 if m[3] else dr)
        if r < 0 or c < 0:
            off.append(1)
            return m[0]
        return f"{m[1]}{col_name(c)}{m[3]}{r + 1}"

    out = outside_strings(formula, lambda part: REF.sub(one, part))
    return None if off else out


def number(text):
    """a plain number, or None: a code with a leading zero (00123) stays text"""
    t = text.strip()
    if not re.fullmatch(r"-?(0|[1-9]\d*)(\.\d+)?([eE][-+]?\d+)?", t):
        return None
    f = float(t)
    return int(f) if f.is_integer() and abs(f) < 1e15 and not re.search(r"[.eE]", t) else f


def load(path):
    low = path.lower()
    if low.endswith((".xlsx", ".xlsm")):
        return load_xlsx(path)
    if low.endswith((".csv", ".tsv", ".txt")):
        rows, _ = read_rows(path)
        cells = {}
        for r, row in enumerate(rows):
            for c, text in enumerate(row):
                if text == "":
                    continue
                n = number(text)
                cells[(r, c)] = Cell(text if n is None else n)
        return [Sheet(path.replace("\\", "/").split("/")[-1], cells)]
    if low.endswith(".xls"):
        raise Unreadable("this is the old .xls format: save it as .xlsx in Excel, Numbers or Google Sheets first")
    raise Unreadable("only .xlsx, .xlsm, .csv and .tsv files can be read")


def read_rows(path):
    """a csv's rows as text, and how it was written: encoding and delimiter"""
    with open(path, "rb") as f:
        raw = f.read()
    encoding = "utf-8-sig"
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        encoding = "utf-16"
    try:
        text = raw.decode(encoding)
    except UnicodeDecodeError:
        encoding = "cp1252"
        text = raw.decode(encoding, errors="replace")
    if "\x00" in text:
        raise Unreadable("this is not a text file, so it cannot be a csv")
    head = text[:20000]
    # the delimiter that splits the first rows most evenly
    best, delimiter = (0, 0), ","
    for d in (",", ";", "\t", "|"):
        widths = [len(r) for r in list(csv.reader(io.StringIO(head), delimiter=d))[:50] if r]
        if len(widths) > 1:
            widths = widths[:-1] if len(text) > len(head) else widths
        usual = max(set(widths), key=widths.count) if widths else 1
        score = (widths.count(usual) if usual > 1 else 0, usual)
        if score > best:
            best, delimiter = score, d
    csv.field_size_limit(10_000_000)
    return list(csv.reader(io.StringIO(text), delimiter=delimiter)), {"encoding": encoding, "delimiter": delimiter}


def parse_xml(z, name):
    data = z.read(name)
    # a workbook never declares a document type; one that does is trying something
    if b"<!DOCTYPE" in data[:4096] or b"<!ENTITY" in data:
        raise Unreadable("the file holds XML a spreadsheet never does")
    return ET.fromstring(data)


def load_xlsx(path):
    try:
        z = zipfile.ZipFile(path)
    except zipfile.BadZipFile:
        raise Unreadable("this is not an .xlsx file, or it is password protected")
    with z:
        names = set(z.namelist())
        if "xl/workbook.xml" not in names:
            raise Unreadable("this is not an .xlsx file")
        if sum(i.file_size for i in z.infolist()) > MAX_UNPACKED:
            raise Unreadable("the file is too large to check here")
        shared = []
        if "xl/sharedStrings.xml" in names:
            for si in parse_xml(z, "xl/sharedStrings.xml").iter(MAIN + "si"):
                # rPh is a reading aid over Japanese text, not the text
                shared.append("".join(t.text or "" for part in si if part.tag != MAIN + "rPh" for t in part.iter(MAIN + "t")))
        percent, dates = formats(z, names)
        targets = {r.get("Id"): r.get("Target") for r in parse_xml(z, "xl/_rels/workbook.xml.rels")}
        book = parse_xml(z, "xl/workbook.xml")
        props = book.find(MAIN + "workbookPr")
        start = datetime(1904, 1, 1) if props is not None and props.get("date1904") in ("1", "true") else datetime(1899, 12, 30)
        out = []
        for s in book.iter(MAIN + "sheet"):
            target = targets.get(s.get(REL)) or ""
            part = target.lstrip("/") if target.startswith("/") else f"xl/{target}"
            if part in names and "worksheet" in part:
                out.append(Sheet(s.get("name"), sheet_cells(parse_xml(z, part), shared, percent, dates, start)))
        return out


def formats(z, names):
    """the cell styles shown as a percent, and those shown as a date"""
    percent, dates = {9, 10}, set(range(14, 23)) | {45, 46, 47}
    if "xl/styles.xml" not in names:
        return set(), set()
    root = parse_xml(z, "xl/styles.xml")
    for f in root.iter(MAIN + "numFmt"):
        code = re.sub(r'"[^"]*"|\[[^\]]*\]|\\.', "", f.get("formatCode") or "")
        if "%" in code:
            percent.add(int(f.get("numFmtId")))
        elif re.search(r"[ymdhs]", code, re.I) and "General" not in code:
            dates.add(int(f.get("numFmtId")))
    xfs = root.find(MAIN + "cellXfs")
    ids = [int(x.get("numFmtId") or 0) for x in xfs] if xfs is not None else []
    return {i for i, n in enumerate(ids) if n in percent}, {i for i, n in enumerate(ids) if n in dates}


def sheet_cells(root, shared, percent, dates, start):
    cells, masters = {}, {}
    r = -1
    for row in root.iter(MAIN + "row"):
        r = int(row.get("r")) - 1 if row.get("r") else r + 1
        c = -1
        for el in row.iter(MAIN + "c"):
            at = re.match(r"([A-Z]+)(\d+)", el.get("r") or "")
            c = col_index(at[1]) if at else c + 1
            kind, style = el.get("t"), int(el.get("s") or 0)
            v = el.find(MAIN + "v")
            value = None if v is None or v.text is None else v.text
            if kind == "s" and value is not None:
                value = shared[int(value)]
            elif kind == "inlineStr":
                value = "".join(t.text or "" for t in el.iter(MAIN + "t"))
            elif kind == "b" and value is not None:
                value = value == "1"
            elif kind in (None, "n") and value is not None:
                value = float(value)
                if style in dates:
                    try:
                        d = start + timedelta(days=value)
                        value = d.strftime("%Y-%m-%d") if d.time() == datetime.min.time() else d.strftime("%Y-%m-%d %H:%M")
                    except OverflowError:
                        pass
                elif value.is_integer() and abs(value) < 1e15:
                    value = int(value)
            f = el.find(MAIN + "f")
            formula = None
            if f is not None:
                group = f.get("si")
                if f.text:
                    formula = "=" + f.text
                    if f.get("t") == "shared":
                        masters[group] = (r, c, formula)
                elif group in masters:
                    mr, mc, text = masters[group]
                    formula = shift(text, r - mr, c - mc)
            if value is None and formula is None:
                continue
            cells[(r, c)] = Cell(value, formula, style in percent)
    return cells
