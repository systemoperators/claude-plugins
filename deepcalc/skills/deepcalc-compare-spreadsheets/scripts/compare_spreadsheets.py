#!/usr/bin/env python3
"""What changed between two versions of a spreadsheet: rows added, removed and moved numbers. Changes nothing.

    python3 compare_spreadsheets.py OLD.xlsx NEW.xlsx [--key "Order ID"] [--json]

Rows are matched by what they hold, so a row inserted at the top does not make every row below it look changed.
With --key, rows are matched by that column's value, whatever order they are in. Works on .xlsx, .csv and .tsv.
"""
import argparse
import difflib
import json
import re
import sys

from sheets import REF, Unreadable, a1, col_name, load, outside_strings

SHOWN = 40


def said(cell):
    if cell is None:
        return "empty"
    v = "TRUE" if cell.value is True else "FALSE" if cell.value is False else "" if cell.value is None else f"{cell.value:.10g}" if isinstance(cell.value, float) else str(cell.value)
    return f"{cell.formula}" + (f" ({v})" if v else "") if cell.formula else v


def table(sheet):
    rows = {}
    for (r, c), x in sheet.cells.items():
        rows.setdefault(r, {})[c] = x
    return rows


def same(a, b, dr):
    """the same cell: its value, or its formula once the rows it reads moved with it"""
    if a is None or b is None:
        return a is b
    if a.formula and b.formula:
        if a.formula == b.formula:
            return True
        moved = outside_strings(a.formula, lambda p: REF.sub(lambda m: m[0] if m[3] else f"{m[1]}{m[2]}{int(m[4]) + dr}", p))
        return moved == b.formula
    return not a.formula and not b.formula and a.value == b.value


def signature(row):
    # a formula by its text without row numbers, so a row that only moved is the same row
    return tuple((c, re.sub(r"\d+", "#", x.formula) if x.formula else x.value) for c, x in sorted(row.items()))


def alike(a, b):
    keys = set(a) | set(b)
    return sum(c in a and c in b and (a[c].value == b[c].value and a[c].value is not None or bool(a[c].formula and b[c].formula)) for c in keys) / max(1, len(keys))


def pair(old, new, key):
    """[(old row or None, new row or None)] in the new sheet's order"""
    o, n = sorted(old), sorted(new)
    if key is not None:
        at = {}
        for r in o:
            at.setdefault(old[r][key].value if key in old[r] else None, []).append(r)
        pairs, used = [], set()
        for r in n:
            match = at.get(new[r][key].value if key in new[r] else None) or []
            found = match.pop(0) if match else None
            used.add(found)
            pairs.append((found, r))
        return pairs + [(r, None) for r in o if r not in used]
    so, sn = [signature(old[r]) for r in o], [signature(new[r]) for r in n]
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, so, sn, autojunk=len(so) > 5000).get_opcodes():
        if op == "equal":
            out += zip(o[i1:i2], n[j1:j2])
            continue
        # inside a changed stretch each new row takes the nearest old row that is mostly the same
        left = o[i1:i2]
        for j in range(j1, j2):
            near = left[:50]
            best = max(near, key=lambda r: alike(old[r], new[n[j]]), default=None)
            if best is not None and (alike(old[best], new[n[j]]) >= 0.5 or (len(new[n[j]]) <= 3 and alike(old[best], new[n[j]]) > 0)):
                skipped = left[:left.index(best)]
                out += [(r, None) for r in skipped]
                left = left[left.index(best) + 1:]
                out.append((best, n[j]))
            else:
                out.append((None, n[j]))
        out += [(r, None) for r in left]
    return out


def compare(a, b, key_name):
    old, new = table(a), table(b)
    key = None
    if key_name:
        columns = [{str(x.value).strip().lower(): c for c, x in t[min(t)].items()} if t else {} for t in (old, new)]
        k = key_name.strip().lower()
        if k not in columns[0] or k not in columns[1]:
            return None
        if columns[0][k] != columns[1][k]:
            raise Unreadable(f'the column "{key_name}" is in another place in the new file, so rows cannot be matched by it')
        key = columns[0][k]
    changed, added, removed = [], [], []
    for r, s in pair(old, new, key):
        if r is None:
            added.append(s)
        elif s is None:
            removed.append(r)
        else:
            for c in sorted(set(old[r]) | set(new[s])):
                x, y = old[r].get(c), new[s].get(c)
                if not same(x, y, s - r):
                    changed.append({"cell": a1(s, c), "was": said(x), "is": said(y), "row": name_of(new[s]), **({"was_in": a1(r, c)} if r != s else {})})
    head = lambda t, r: " | ".join(said(x) for _, x in sorted(t[r].items()))[:160]
    return {"sheet": b.name, "changed": changed,
            "added": [{"row": r + 1, "holds": head(new, r)} for r in added],
            "removed": [{"row": r + 1, "held": head(old, r)} for r in sorted(removed)]}


def name_of(row):
    return next((str(x.value) for _, x in sorted(row.items()) if isinstance(x.value, str) and x.formula is None and x.value.strip()), "")


def main():
    p = argparse.ArgumentParser(description="What changed between two versions of a spreadsheet.")
    p.add_argument("old")
    p.add_argument("new")
    p.add_argument("--key", help="the header of a column that names each row, like an order number")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    try:
        old, new = load(a.old), load(a.new)
        # one sheet on each side is the same sheet whatever it is called (a csv is named by its file)
        if len(old) == len(new) == 1:
            old = [old[0]._replace(name=new[0].name)]
        was = {s.name: s for s in old}
        results = [compare(was[s.name], s, a.key) for s in new if s.name in was]
        if a.key and not any(results):
            raise Unreadable(f'no worksheet has a column headed "{a.key}" in both files')
    except (Unreadable, OSError) as e:
        sys.exit(f"Could not compare: {e}")
    results = [r for r in results if r]
    now = {s.name for s in new}
    extra, gone = [s.name for s in new if s.name not in was], [n for n in was if n not in now]
    if a.json:
        print(json.dumps({"worksheets_added": extra, "worksheets_removed": gone, "worksheets": results}, indent=1))
        return
    if extra:
        print(f"Worksheets added: {', '.join(extra)}")
    if gone:
        print(f"Worksheets removed: {', '.join(gone)}")
    quiet = True
    for r in results:
        if not (r["changed"] or r["added"] or r["removed"]):
            continue
        quiet = False
        print(f"\n{r['sheet']}: {len(r['changed'])} cells changed, {len(r['added'])} rows added, {len(r['removed'])} rows removed")
        for x in r["changed"][:SHOWN]:
            print(f"- {x['cell']}{' ' + x['row'] if x['row'] else ''}: {x['was']} → {x['is']}")
        for x in r["added"][:SHOWN]:
            print(f"- row {x['row']} added: {x['holds']}")
        for x in r["removed"][:SHOWN]:
            print(f"- row {x['row']} removed: {x['held']}")
        rest = sum(max(0, len(r[k]) - SHOWN) for k in ("changed", "added", "removed"))
        if rest:
            print(f"- and {rest} more (--json lists them all)")
    if quiet and not extra and not gone:
        print("The two hold the same values and formulas.")


if __name__ == "__main__":
    main()
