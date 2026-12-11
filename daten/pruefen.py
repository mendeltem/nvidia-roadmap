"""Checks daten/ki-ziele.json before it goes into the page. Returns a list of error texts (empty = fine).
    python3 daten/pruefen.py          prints the errors, exit code 1 if there are any
Rules: unique ids; every prerequisite exists; an arrow points to a later stage or stays within one stage (drawn beside the column); no two goals in one cell (boxes in one stage need a full row between them); every goal lies in the rows of its branch; known status values."""
import json, os, sys

STATUS = {"erreicht", "teilweise", "offen"}
DAUER = {"langsam", "mittel", "schnell"}


def fehler(d):
    err = []
    ziele, aeste, laender = d.get("ziele", []), d.get("aeste", []), d.get("laender", {})
    ids = [n.get("id") for n in ziele]
    for i in {i for i in ids if ids.count(i) > 1}:
        err.append(f"id '{i}' kommt mehrfach vor")
    by = {n["id"]: n for n in ziele if n.get("id")}
    ast_rows = {a["id"]: a.get("z") for a in aeste}   # z None = spans all branches (Z)
    zellen = {}
    for n in ziele:
        name = f"'{n.get('t', n.get('id'))}'"
        if not n.get("id") or not n.get("t"):
            err.append(f"{name}: id und Titel fehlen"); continue
        if not isinstance(n.get("s"), int) or not 0 <= n["s"] <= 6:
            err.append(f"{name}: Stufe muss 0 bis 6 sein")
        if n.get("st") not in STATUS:
            err.append(f"{name}: Stand '{n.get('st')}' unbekannt")
        if n.get("d") not in DAUER:
            err.append(f"{name}: Vorsprung '{n.get('d')}' unbekannt")
        r = ast_rows.get(n.get("ast"), "fehlt")
        if r == "fehlt":
            err.append(f"{name}: Ast '{n.get('ast')}' unbekannt")
        elif r is not None and not r[0] <= n.get("z", -1) <= r[1] + 0.5:
            err.append(f"{name}: Zeile {n.get('z')} liegt nicht im Ast {n['ast']} (Zeilen {r[0]}-{r[1]})")
        for (s2, z2), t2 in zellen.items():
            if s2 == n.get("s") and abs(z2 - n.get("z", 0)) < 1:
                err.append(f"{name} und '{t2}' liegen übereinander (Stufe {s2}, Zeilen {z2} und {n.get('z')})")
        zellen[(n.get("s"), n.get("z"))] = n["t"]
        for c, _ in n.get("vorne", []):
            if c not in laender:
                err.append(f"{name}: Land '{c}' unbekannt")
        for b in n.get("h", []):   # h = speeds it up, not needed (dashed line)
            if b not in by: err.append(f"{name}: beschleunigendes Ziel '{b}' gibt es nicht")
            elif by[b]["s"] > n["s"]: err.append(f"{name} wird von '{by[b]['t']}' beschleunigt, das liegt nicht davor")
            elif b in n.get("b", []): err.append(f"{name}: '{b}' steht in b und h")
        for b in n.get("b", []):
            a = by.get(b)
            if a is None:
                err.append(f"{name}: Voraussetzung '{b}' gibt es nicht"); continue
            if a["s"] > n["s"]:   # same stage is allowed (short line or bracket beside the column)
                err.append(f"{name} braucht '{a['t']}', das liegt nicht davor (Pfeil muss nach rechts zeigen)")
    # cycles
    seen, stack = set(), set()
    def walk(i):
        if i in stack: return True
        if i in seen: return False
        seen.add(i); stack.add(i)
        hit = any(walk(b) for b in by.get(i, {}).get("b", []) if b in by)
        stack.discard(i); return hit
    if any(walk(i) for i in by):
        err.append("Kreis in den Voraussetzungen")
    return err


if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "ki-ziele.json")
    e = fehler(json.load(open(p, encoding="utf-8")))
    print("\n".join(e) if e else "ok")
    sys.exit(1 if e else 0)
