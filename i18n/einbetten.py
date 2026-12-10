"""Embed i18n/ki-ziele.en.json into ki-ziele.html (between <!--i18n--> and <!--/i18n-->), for the page's DE/EN switch.
    python3 i18n/einbetten.py        after every change to the dictionary
A German text in ki-ziele.html without an entry stays German in the English view: add the German text as key, exactly
as it appears in the data (whole string) or as a whole text node of the HTML."""
import json, os, re
d = os.path.dirname(os.path.abspath(__file__))
p = f"{d}/../ki-ziele.html"
en = json.load(open(f"{d}/ki-ziele.en.json", encoding="utf-8"))
blob = json.dumps(en, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
s = open(p, encoding="utf-8").read()
s2, n = re.subn(r"<!--i18n-->.*?<!--/i18n-->", lambda _: f'<!--i18n--><script id="i18n-en" type="application/json">{blob}</script><!--/i18n-->', s, flags=re.S)
assert n == 1, "marker <!--i18n--> not found"
open(p, "w", encoding="utf-8").write(s2)
print(f"embedded {len(en)} entries")
