#!/usr/bin/env python3
"""Says what is untidy in a csv, and writes a clean copy with the fixes the person picked. The file itself is never changed.

    python3 clean_csv.py FILE.csv                          say what is there, write nothing
    python3 clean_csv.py FILE.csv --fix spaces,dates       write FILE-clean.csv with those fixes
    python3 clean_csv.py FILE.csv --fix all --out OUT.csv  every fix, to a name of your own

The fixes: spaces, empty (rows and columns with nothing in them), duplicates (rows the same in every column),
spelling (one name written several ways takes its commonest form), dates (one format, 2026-12-31), numbers
($1,200.50 becomes 1200.50). A date that could be read two ways is reported and never changed.
"""
import argparse
import csv
import os
import re
import sys
from datetime import date

from sheets import Unreadable, col_name, read_rows

FIXES = ["spaces", "empty", "spelling", "dates", "numbers", "duplicates"]
MONTHS = {m: i % 12 + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec january february march april may june july august september october november december".split())}
SLASHED = re.compile(r"(\d{1,2})([/.\-])(\d{1,2})\2(\d{4}|\d{2})")
MONEY = re.compile(r"([-(]?)\s*[$€£]?\s*(-?)\s*(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s*\)?")


def safe_date(y, m, d):
    try:
        return date(y, m, d).isoformat()
    except ValueError:
        return None


def year(text):
    n = int(text)
    return n if n > 99 else 2000 + n if n < 70 else 1900 + n


def named_date(text):
    """2026-12-31, 2026/12/31, 31 Dec 2026 or December 31, 2026; None for anything else"""
    t = text.strip()
    m = re.fullmatch(r"(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})", t)
    if m:
        return safe_date(int(m[1]), int(m[2]), int(m[3]))
    m = re.fullmatch(r"(\d{1,2})[ \-]([A-Za-z]{3,9})\.?,?[ \-](\d{4}|\d{2})", t)
    if m and m[2].lower() in MONTHS:
        return safe_date(year(m[3]), MONTHS[m[2].lower()], int(m[1]))
    m = re.fullmatch(r"([A-Za-z]{3,9})\.? (\d{1,2}),? (\d{4})", t)
    if m and m[1].lower() in MONTHS:
        return safe_date(int(m[3]), MONTHS[m[1].lower()], int(m[2]))
    return None


def dates_of(values):
    """each value as an ISO date when the column shows how to read it, and the ones it cannot settle"""
    out, open_ = {}, set()
    pairs = {v: SLASHED.fullmatch(v.strip()) for v in values}
    day_first = any(m and int(m[1]) > 12 for m in pairs.values())
    month_first = any(m and int(m[3]) > 12 for m in pairs.values())
    for v, m in pairs.items():
        if not m:
            iso = named_date(v)
            if iso:
                out[v] = iso
            continue
        a, b, y = int(m[1]), int(m[3]), year(m[4])
        if a > 12:
            iso = safe_date(y, b, a)
        elif b > 12:
            iso = safe_date(y, a, b)
        elif a == b:
            iso = safe_date(y, a, b)
        elif day_first != month_first:
            iso = safe_date(y, b, a) if day_first else safe_date(y, a, b)
        else:
            iso = None  # nothing in the column says which comes first, or it holds both
        if iso:
            out[v] = iso
        else:
            open_.add(v)
    return out, open_


def money(text):
    """a plain number behind a currency sign, thousands commas or brackets; None when it is not one"""
    t = text.strip()
    m = MONEY.fullmatch(t)
    if not m or not re.search(r"[$€£,()]", t) or (m[1] == "(") != t.endswith(")"):
        return None
    minus = m[1] in ("-", "(") or m[2] == "-"
    return ("-" if minus else "") + m[3].replace(",", "") + (m[4] or "")


def study(rows, decimal_comma):
    """what is untidy, and the change each fix would make: {fix: {(row, column): new text}} and the rows to leave out"""
    said, change, drop = [], {f: {} for f in FIXES}, {}
    header, body = rows[0], rows[1:]
    width = max(len(r) for r in rows)
    uneven = [i for i, r in enumerate(rows) if any(r) and len(r) != len(header)]
    if uneven:
        said.append(("report", f"{len(uneven)} rows have a different number of columns than the header, the first at line {uneven[0] + 1}: look at them before any fix"))
    again = sorted({h for h in header if h.strip() and header.count(h) > 1})
    if again:
        said.append(("report", f"the header has the same name twice: {', '.join(again)}"))
    broken = sum("\ufffd" in x or "Ã" in x for r in rows for x in r)
    if broken:
        said.append(("report", f"{broken} cells have broken letters (Ã©, �): the file was saved with the wrong encoding somewhere before"))

    clean = [[re.sub(r"[\s\u00a0]+", " ", x).strip() for x in r] for r in rows]
    for i, r in enumerate(rows):
        for c, x in enumerate(r):
            if clean[i][c] != x:
                change["spaces"][(i, c)] = clean[i][c]
    if change["spaces"]:
        said.append(("spaces", f"{len(change['spaces'])} cells have extra spaces or line breaks"))

    empty_rows = {i for i in range(1, len(rows)) if not any(clean[i])}
    empty_cols = {c for c in range(width) if not any(c < len(r) and r[c] for r in clean)}
    if empty_rows or empty_cols:
        said.append(("empty", f"{len(empty_rows)} rows and {len(empty_cols)} columns are empty"))
    drop["empty"] = empty_rows
    drop["columns"] = empty_cols

    for c in range(width):
        name = clean[0][c] if c < len(clean[0]) and clean[0][c] else f"column {col_name(c)}"
        cells = [(i, clean[i][c]) for i in range(1, len(rows)) if c < len(clean[i]) and clean[i][c]]
        if not cells:
            continue
        values = {v for _, v in cells}

        dates, unsure = dates_of(values)
        if len(dates) + len(unsure) >= 0.6 * len(values):
            changed = {(i, c): dates[v] for i, v in cells if v in dates and dates[v] != v}
            change["dates"].update(changed)
            if changed:
                example = next(v for i, v in cells if (i, c) in changed)
                said.append(("dates", f"{name}: {len(changed)} dates in other formats than 2026-12-31 (\"{example}\" is {dates[example]})"))
            if unsure:
                said.append(("report", f"{name}: {sum(v in unsure for _, v in cells)} dates could be read two ways (\"{sorted(unsure)[0]}\"): ask which comes first, the day or the month"))
            continue

        plain = sum(bool(re.fullmatch(r"-?\d+(\.\d+)?", v)) for _, v in cells)
        numbers = {} if decimal_comma else {(i, c): money(v) for i, v in cells if money(v) is not None}
        if numbers and len(numbers) + plain >= 0.6 * len(cells):
            change["numbers"].update(numbers)
            example = next(v for i, v in cells if (i, c) in numbers)
            said.append(("numbers", f"{name}: {len(numbers)} numbers carry a currency sign, commas or brackets (\"{example}\" is {money(example)})"))
            signs = {s for v in values for s in "$€£" if s in v}
            if len(signs) > 1:
                said.append(("report", f"{name} mixes currencies ({', '.join(sorted(signs))}): the numbers cannot be added up as they are"))
            continue

        # one name in several forms: capitals, a full stop, a hyphen
        ways = {}
        for i, v in cells:
            ways.setdefault(re.sub(r"[\s.\-_]+", " ", v).strip().casefold(), {}).setdefault(v, []).append(i)
        mixed = [s for k, s in ways.items() if len(s) > 1 and re.search(r"[^\W\d]", k)]
        for spellings in mixed:
            ranked = sorted(spellings.items(), key=lambda kv: (-len(kv[1]), kv[0].isupper() or kv[0].islower(), kv[0]))
            for w, places in ranked[1:]:
                change["spelling"].update({(i, c): ranked[0][0] for i in places})
        if mixed:
            shown = "; ".join(", ".join(f'"{w}"' for w in sorted(s, key=lambda w: -len(s[w]))) for s in mixed[:3])
            many = "name" if len(mixed) == 1 else "names"
            said.append(("spelling", f"{name}: {len(mixed)} {many} written more than one way ({shown}{'; and more' if len(mixed) > 3 else ''})"))
    return said, change, drop


def apply(rows, fixes, change, drop):
    out = [list(r) for r in rows]
    # spaces first: the other fixes were worked out on the text without them
    for f in ("spaces", "spelling", "dates", "numbers"):
        if f in fixes:
            for (i, c), v in change[f].items():
                out[i][c] = v
    keep = list(range(len(rows)))
    if "empty" in fixes:
        keep = [i for i in keep if i not in drop["empty"]]
    if "duplicates" in fixes:
        seen, kept = set(), []
        for i in keep:
            row = tuple(out[i])
            if i and any(row) and row in seen:
                continue
            seen.add(row)
            kept.append(i)
        keep = kept
    cols = drop["columns"] if "empty" in fixes else set()
    return [[x for c, x in enumerate(out[i]) if c not in cols] for i in keep]


def main():
    p = argparse.ArgumentParser(description="Say what is untidy in a csv, and write a clean copy.")
    p.add_argument("file")
    p.add_argument("--fix", help=f"all, or some of {','.join(FIXES)}")
    p.add_argument("--out", help="the clean copy's name (FILE-clean.csv when absent)")
    a = p.parse_args()
    fixes = FIXES if a.fix == "all" else [x.strip() for x in (a.fix or "").split(",") if x.strip()]
    unknown = [f for f in fixes if f not in FIXES]
    if unknown:
        p.error(f"no fix named {', '.join(unknown)}; the fixes are {', '.join(FIXES)}")
    try:
        rows, how = read_rows(a.file)
    except (Unreadable, OSError) as e:
        sys.exit(f"Could not read {a.file}: {e}")
    if not rows:
        sys.exit(f"{a.file} is empty")
    # a semicolon file from Europe writes 1.234,50: its numbers are left as they are
    said, change, drop = study(rows, how["delimiter"] == ";")
    before = len(rows) - 1
    everything = apply(rows, [f for f in FIXES if f != "duplicates"], change, drop)
    same = len(everything) - len(apply(rows, FIXES, change, drop))
    exact = len(rows) - len(apply(rows, ["duplicates"], change, drop))
    if same or exact:
        said.append(("duplicates", f"{exact} rows repeat another row exactly" + (f", {same} once the other fixes are made" if same != exact else "")))
    names = {",": "commas", ";": "semicolons", "\t": "tabs", "|": "bars"}
    print(f"{before} rows, {max(len(r) for r in rows)} columns, separated by {names[how['delimiter']]}, {how['encoding'].replace('-sig', '')}")
    for fix, text in said:
        print(f"- [{fix}] {text}" if fix != "report" else f"- [for a person] {text}")
    if not said:
        print("Nothing to clean.")
    if not fixes:
        if any(f != "report" for f, _ in said):
            print("\nNothing was written. Pick the fixes with --fix")
        return
    out = a.out or os.path.splitext(a.file)[0] + "-clean.csv"
    if os.path.exists(out) and os.path.samefile(out, a.file):
        sys.exit("The clean copy needs another name: this script never writes over the file it read")
    result = apply(rows, fixes, change, drop)
    with open(out, "w", newline="", encoding="utf-8") as f:
        csv.writer(f, delimiter=how["delimiter"]).writerows(result)
    print(f"\nWrote {out}: {len(result) - 1} rows (from {before}), fixes: {', '.join(fixes)}. {a.file} is as it was.")


if __name__ == "__main__":
    main()
