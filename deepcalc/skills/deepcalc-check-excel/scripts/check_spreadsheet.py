#!/usr/bin/env python3
"""Finds the mistakes that make a spreadsheet's numbers wrong. Reads the file, changes nothing, sends nothing.

    python3 check_spreadsheet.py FILE.xlsx [--sheet NAME] [--json]

What it looks for:
  error          a cell that shows #REF!, #DIV/0! and the like, where it starts
  typed-over     a number typed where the rest of the row or column has a formula
  pattern-break  a formula unlike its neighbours on both sides
  total-misses   a SUM that stops short of a row or column beside it
  percent-whole  a percent typed as a whole number: 6 where the formulas need 6%
  text-number    a number stored as text, which SUM skips
  hidden-number  a number typed inside a formula, which nobody sees
  same-text      one name written several ways (North, north, NORTH)
  odd-number     a value far from the rest of its column

The first six are "fix": they make a number wrong. The last three are "look": a person decides.
"""
import argparse
import json
import re
import statistics
import sys

from sheets import REF, Unreadable, a1, col_index, col_name, load, outside_strings, shift

ERROR = re.compile(r"#(REF!|DIV/0!|VALUE!|N/A|NAME\?|NUM!|NULL!|SPILL!|CALC!)")
SUM = re.compile(r"SUM\(\s*(\$?)([A-Z]{1,3})(\$?)([1-9]\d*)\s*:\s*(\$?)([A-Z]{1,3})(\$?)([1-9]\d*)\s*\)", re.I)
# units and identities, not hidden assumptions
PLAIN = {"0", "1", "2", "7", "10", "12", "24", "52", "60", "100", "365", "1000"}
AFTER = re.compile(r"[@)]\s*[*/+\-]\s*(\d+(?:\.\d+)?%?)(?![\d.])")
BEFORE = re.compile(r"(?<![\d.A-Za-z_])(\d+(?:\.\d+)?%?)\s*[*/+\-]\s*[@(]")
SHOWN = 30
ORDER = ["error", "typed-over", "pattern-break", "total-misses", "percent-whole", "text-number", "hidden-number", "same-text", "odd-number"]
FIX = set(ORDER[:6])


PERCENT = re.compile(r"\b(growth|churn|margin)\b|%|\brate\b", re.I)


def is_number(cell):
    return cell is not None and cell.formula is None and isinstance(cell.value, (int, float)) and not isinstance(cell.value, bool)


def shape(formula, r, c):
    """a formula by what it reads relative to its own cell, so a copied one has the same shape"""
    def one(m):
        col = f"C{col_index(m[2])}" if m[1] else f"C[{col_index(m[2]) - c}]"
        row = f"R{int(m[4]) - 1}" if m[3] else f"R[{int(m[4]) - 1 - r}]"
        return row + col
    return re.sub(r"\s+", "", outside_strings(formula, lambda p: REF.sub(one, p))).upper()


def label(cells, r, c):
    """what a person calls a cell: its row's first text, and its column's header"""
    row = next((cells[(r, x)].value for x in range(c) if (r, x) in cells and isinstance(cells[(r, x)].value, str) and cells[(r, x)].formula is None), None)
    top = next((cells[(x, c)].value for x in range(r) if (x, c) in cells and isinstance(cells[(x, c)].value, str) and cells[(x, c)].formula is None), None)
    said = ", ".join(str(x).strip() for x in (row, top) if x and str(x).strip())
    return f"{said} ({a1(r, c)})" if said else a1(r, c)


def runs(cells):
    """unbroken stretches of three cells or more, along rows and down columns"""
    for axis in (0, 1):
        lines = {}
        for at in cells:
            lines.setdefault(at[axis], []).append(at[1 - axis])
        for line, places in lines.items():
            places.sort()
            run = []
            for p in places + [None]:
                if run and (p is None or p != run[-1] + 1):
                    if len(run) >= 3:
                        yield "row" if axis == 0 else "column", [(line, x) if axis == 0 else (x, line) for x in run]
                    run = []
                if p is not None:
                    run.append(p)


def check(sheet):
    cells, found, seen = sheet.cells, [], set()

    def add(kind, where, message, fix=None):
        key = (kind, tuple(where))
        if key not in seen:
            seen.add(key)
            found.append({"kind": kind, "group": "fix" if kind in FIX else "look", "sheet": sheet.name,
                          "cells": [a1(*x) for x in where], "message": message, **({"fix": fix} if fix else {})})

    errors = {at for at, x in cells.items() if isinstance(x.value, str) and ERROR.fullmatch(x.value)}
    for at in sorted(errors):
        reads = reads_of(cells[at].formula, cells) if cells[at].formula else set()
        if reads & errors:
            continue  # it starts somewhere else
        add("error", [at], f"{cells[at].value} starts in {label(cells, *at)}")

    # a formula in the middle of a run, unlike both neighbours; or a number typed over one
    for line, run in runs(cells):
        shapes = [shape(cells[x].formula, *x) if cells[x].formula else None for x in run]
        real = [s for s in shapes if s]
        if len(real) < 2:
            continue
        usual = max(set(real), key=real.count)
        if real.count(usual) < 2 or real.count(usual) / len(real) < 0.6:
            continue
        for i, at in enumerate(run):
            if shapes[i] == usual:
                continue
            both = 0 < i < len(run) - 1 and shapes[i - 1] == usual and shapes[i + 1] == usual
            tail = i == len(run) - 1 and i >= 3 and all(s == usual for s in shapes[i - 3:i])
            if not both and not tail:
                continue
            before = run[i - 1]
            fixed = shift(cells[before].formula, at[0] - before[0], at[1] - before[1])
            if not fixed:
                continue
            fix = [{"cell": a1(*at), "formula": fixed}]
            if is_number(cells[at]):
                add("typed-over", [at], f"{label(cells, *at)} is a typed number, {cells[at].value}, where the rest of the {line} has a formula", fix)
            elif cells[at].formula:
                stuck = re.sub(r"\s", "", cells[at].formula) == re.sub(r"\s", "", cells[before].formula)
                if both or stuck:
                    add("pattern-break", [at], f"{label(cells, *at)} does not follow the rest of its {line}: {cells[at].formula}", fix)

    totals(cells, add)
    percents(cells, add)

    # numbers as text, in a column (or row) of numbers
    columns = {}
    for (r, c), x in cells.items():
        columns.setdefault(c, []).append((r, x))
    for c, items in sorted(columns.items()):
        items.sort(key=lambda i: i[0])
        numbers = [x.value for _, x in items if is_number(x)]
        texts = [(r, c) for r, x in items if x.formula is None and isinstance(x.value, str) and re.fullmatch(r"\s*[-$€£]?\s*\d[\d,]*(\.\d+)?\s*%?\s*", x.value)
                 and not re.match(r"\s*0\d", x.value)]
        if texts and len(numbers) >= max(2, len(texts)):
            add("text-number", texts, f"{listed(texts)} in column {col_name(c)} {'is a number' if len(texts) == 1 else 'are numbers'} stored as text, so SUM skips {'it' if len(texts) == 1 else 'them'}")

        # one name written several ways
        ways = {}
        for r, x in items:
            if x.formula is None and isinstance(x.value, str) and x.value.strip():
                ways.setdefault(re.sub(r"\s+", " ", x.value.strip()).casefold(), {}).setdefault(x.value, []).append((r, c))
        several = [w for w in ways.values() if len(w) > 1]
        names = []
        for spellings in several:
            ranked = sorted(spellings.items(), key=lambda kv: (-len(kv[1]), kv[0]))
            names.append((sorted(at for _, places in ranked[1:] for at in places), ", ".join(f'"{w}" ({len(p)})' for w, p in ranked)))
        if len(names) > 3:
            add("same-text", sorted(at for places, _ in names for at in places),
                f"{len(names)} names written more than one way in column {col_name(c)}, like {names[0][1]}")
        else:
            for places, said in names:
                add("same-text", places, f"One name written several ways in column {col_name(c)}: {said}")

        # far from the rest: outside five times the middle half's spread, in a column of ten numbers or more
        typed = [(r, x.value) for r, x in items if is_number(x)]
        if len(typed) >= 10:
            values = sorted(v for _, v in typed)
            q1, _, q3 = statistics.quantiles(values, n=4)
            spread = max(q3 - q1, abs(statistics.median(values)) * 0.05)
            odd = [(r, v) for r, v in typed if spread > 0 and (v > q3 + 5 * spread or v < q1 - 5 * spread)]
            if len(odd) <= 3:  # more than a few, and the column is simply spread wide
                for r, v in odd:
                    add("odd-number", [(r, c)], f"{label(cells, r, c)} is {v}, far from the rest of its column ({values[1]} to {values[-2]})")

    hidden = {}
    for at, x in sorted(cells.items()):
        if x.formula:
            text = outside_strings(re.sub(r"(?:'[^']*'|[A-Za-z0-9_.]+)!", "", x.formula), lambda p: REF.sub("@", p))
            if "@" in text:
                for n in {m[1] for rx in (AFTER, BEFORE) for m in rx.finditer(text)} - PLAIN:
                    hidden.setdefault(n, []).append(at)
    for n, where in hidden.items():
        add("hidden-number", where, f"{n} is typed inside the formula in {label(cells, *where[0])}" if len(where) == 1
            else f"{n} is typed inside {len(where)} formulas, from {label(cells, *where[0])}")
    return found


def listed(places):
    shown = ", ".join(a1(*x) for x in places[:5])
    return shown + (f" and {len(places) - 5} more" if len(places) > 5 else "")


def reads_of(formula, cells):
    """the cells of its own sheet a formula reads"""
    text = re.sub(r"(?:'[^']*'|[A-Za-z0-9_.]+)!\$?[A-Z]+\$?\d+(?::\$?[A-Z]+\$?\d+)?", "", formula)
    out = set()
    for m in re.finditer(r"\$?([A-Z]{1,3})\$?([1-9]\d*)(?::\$?([A-Z]{1,3})\$?([1-9]\d*))?", text):
        r1, c1 = int(m[2]) - 1, col_index(m[1])
        r2, c2 = (int(m[4]) - 1, col_index(m[3])) if m[3] else (r1, c1)
        if (r2 - r1 + 1) * (c2 - c1 + 1) > len(cells):
            out |= {at for at in cells if r1 <= at[0] <= r2 and c1 <= at[1] <= c2}
        else:
            out |= {(r, c) for r in range(r1, r2 + 1) for c in range(c1, c2 + 1)}
    return out


def totals(cells, add):
    """a SUM with numbers between the end of its range and itself; totals that miss the same rows are one finding"""
    counts = lambda r, c: is_number(cells.get((r, c))) or ((r, c) in cells and cells[(r, c)].formula is not None)
    groups = {}
    for (r, c), x in sorted(cells.items()):
        for m in SUM.finditer(x.formula or ""):
            c1, r1, c2, r2 = col_index(m[2]), int(m[4]) - 1, col_index(m[6]), int(m[8]) - 1
            missed = []
            if c1 == c2 == c and r > r2 + 1:
                n = r2 + 1
                while n < r and counts(n, c):
                    missed.append((n, c))
                    n += 1
                end = f"{m[5]}{m[6]}{m[7]}{n}"
                key = ("row", r, tuple(a for a, _ in missed))
            elif r1 == r2 == r and c > c2 + 1:
                n = c2 + 1
                while n < c and counts(r, n):
                    missed.append((r, n))
                    n += 1
                end = f"{m[5]}{col_name(n - 1)}{m[7]}{m[8]}"
                key = ("column", c, tuple(b for _, b in missed))
            if not missed:
                continue
            fixed = x.formula[:m.start()] + f"SUM({m[1]}{m[2]}{m[3]}{m[4]}:{end})" + x.formula[m.end():]
            groups.setdefault(key, []).append(((r, c), missed, {"cell": a1(r, c), "formula": fixed}))
    for (axis, line, missed), group in groups.items():
        first = group[0][1]
        name = ", ".join(label(cells, *x) for x in first[:3]) if len(group) == 1 else ", ".join(
            str(cells[(n, 0)].value) if axis == "row" and (n, 0) in cells else (str(n + 1) if axis == "row" else col_name(n)) for n in missed[:5])
        said = f"The total in {a1(*group[0][0])} leaves out" if len(group) == 1 else f"The {len(group)} totals in {axis} {line + 1 if axis == 'row' else col_name(line)} leave out"
        add("total-misses", [g[0] for g in group], f"{said} {name}", [g[2] for g in group])


def percents(cells, add):
    """a cell its label calls a percent, holding 1 to 100 with no % format, that formulas multiply by as it is"""
    formulas = [x.formula for x in cells.values() if x.formula]
    for (r, c), x in sorted(cells.items()):
        if not is_number(x) or x.percent or not 1 < x.value <= 100:
            continue
        name = next((cells[(r, n)].value for n in range(c - 1, -1, -1) if (r, n) in cells and isinstance(cells[(r, n)].value, str)), "")
        if not PERCENT.search(name):
            continue
        ref = rf"(?<![A-Za-z!$])\$?{col_name(c)}\$?{r + 1}(?!\d)"
        used = [f for f in formulas if re.search(ref, f)]
        growth = any(re.search(rf"1\s*[+\-]\s*{ref}", f) for f in used)
        times = any(re.search(rf"\*\s*{ref}|{ref}\s*\*", f) for f in used)
        divided = any(re.search(rf"{ref}\s*/\s*100(?!\d)", f) for f in used)
        # an hourly rate times hours is money: "rate" alone needs a % or the 1+x of growth
        sure = re.search(r"%|growth|churn|margin|tax|interest|discount", name, re.I)
        if not divided and (growth or (times and sure)):
            add("percent-whole", [(r, c)], f"{label(cells, r, c)} is {x.value}, which the formulas read as {x.value * 100:g}%",
                [{"cell": a1(r, c), "formula": f"{x.value / 100:g}"}])


def main():
    p = argparse.ArgumentParser(description="Find the mistakes in a spreadsheet. Changes nothing.")
    p.add_argument("file")
    p.add_argument("--sheet", help="only this worksheet")
    p.add_argument("--json", action="store_true", help="the findings as JSON")
    a = p.parse_args()
    try:
        sheets = load(a.file)
    except (Unreadable, OSError) as e:
        sys.exit(f"Could not read {a.file}: {e}")
    if a.sheet:
        names = [s.name for s in sheets]
        sheets = [s for s in sheets if s.name == a.sheet]
        if not sheets:
            sys.exit(f"No worksheet named {a.sheet}. The file has: {', '.join(names)}")
    found = [f for s in sheets for f in check(s)]
    found.sort(key=lambda f: ORDER.index(f["kind"]))
    formulas = sum(1 for s in sheets for x in s.cells.values() if x.formula)
    unsaved = sum(1 for s in sheets for x in s.cells.values() if x.formula and x.value is None)
    if a.json:
        print(json.dumps({"sheets": [{"name": s.name, "cells": len(s.cells)} for s in sheets], "formulas": formulas, "formulas_without_values": unsaved, "findings": found}, indent=1))
        return
    print(f"{len(sheets)} worksheet(s), {sum(len(s.cells) for s in sheets)} cells, {formulas} formulas")
    if unsaved:
        print(f"{unsaved} formulas were saved without their results, so an error in them would not show here")
    for group, title in (("fix", "To fix"), ("look", "Does this look right?")):
        some = [f for f in found if f["group"] == group]
        if some:
            print(f"\n{title} ({len(some)})")
        if len(some) > SHOWN:
            print(f"The first {SHOWN}; --json lists them all")
        for f in some[:SHOWN]:
            print(f"- {f['sheet']}!{f['cells'][0]}: {f['message']}")
            for x in f.get("fix", [])[:3]:
                print(f"    {x['cell']} would be {x['formula']}")
            if len(f.get("fix", [])) > 3:
                print(f"    and {len(f['fix']) - 3} more the same way (--json lists them)")
    if not found:
        print("\nNothing found. This checks formulas and patterns, not whether the numbers themselves are true.")


if __name__ == "__main__":
    main()
