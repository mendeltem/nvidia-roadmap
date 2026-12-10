"""Builds ki-ziele.html from its data: embeds daten/ki-ziele.json (goals, branches, countries) between <!--daten-->
markers and i18n/ki-ziele.en.json (English dictionary) between <!--i18n--> markers. Checks the data first
(daten/pruefen.py) and stops without writing if there is an error.
    python3 i18n/einbetten.py        after every change to the data or the dictionary
The editor on Alita (werkzeuge/ki-ziele-editor) calls this too.
A German text without an entry in the dictionary stays German in the English view: add the German text as key,
exactly as it appears in the data (whole string) or as a whole text node of the HTML."""
import json, os, re, sys

d = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(d, "..", "daten"))
from pruefen import fehler



def blob(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def bauen(html_text, daten, en):
    """Returns html_text with data and dictionary embedded. Raises ValueError with the data errors."""
    err = fehler(daten)
    if err:
        raise ValueError("\n".join(err))
    s, n1 = re.subn(r"<!--daten-->.*?<!--/daten-->", lambda _: f'<!--daten--><script id="kz-daten" type="application/json">{blob(daten)}</script><!--/daten-->', html_text, flags=re.S)
    s, n2 = re.subn(r"<!--i18n-->.*?<!--/i18n-->", lambda _: f'<!--i18n--><script id="i18n-en" type="application/json">{blob(en)}</script><!--/i18n-->', s, flags=re.S)
    if n1 != 1 or n2 != 1:
        raise ValueError("marker <!--daten--> or <!--i18n--> not found")
    return s


if __name__ == "__main__":
    p = f"{d}/../ki-ziele.html"
    daten = json.load(open(f"{d}/../daten/ki-ziele.json", encoding="utf-8"))
    en = json.load(open(f"{d}/ki-ziele.en.json", encoding="utf-8"))
    try:
        s = bauen(open(p, encoding="utf-8").read(), daten, en)
    except ValueError as e:
        print(f"not embedded, the data has errors:\n{e}"); sys.exit(1)
    open(p, "w", encoding="utf-8").write(s)
    print(f"embedded {len(daten['ziele'])} goals and {len(en)} English entries")
