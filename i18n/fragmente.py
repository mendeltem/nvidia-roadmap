"""Text fragments of nvidia-roadmap.html, the same way the language switch (i18n/lang.js) sees them:
every text node outside <script>/<style> and outside the dated news blocks (<!--m--> ... <!--/m-->, those carry
both languages themselves), plus title/aria-label attributes and the <title>. Whitespace collapsed.
    python3 i18n/fragmente.py            list the fragments that have no entry in i18n/en.json ("complete" = nothing missing)
New German text on the page: add its English to en.json, or the fragment to gleich.json if it stays the same."""
import json, re, sys
from html.parser import HTMLParser

def fragmente(src):
    s = re.sub(r"<!--m-->.*?<!--/m-->", "", src, flags=re.S)
    out = [" ".join(re.search(r"<title>(.*?)</title>", s, re.S).group(1).split())]
    class P(HTMLParser):
        skip = 0
        def handle_starttag(self, tag, attrs):
            if tag in ("script", "style", "title"): self.skip += 1
            out.extend(" ".join(v.split()) for k, v in attrs if k in ("title", "aria-label") and v and v.strip())
        def handle_endtag(self, tag):
            if tag in ("script", "style", "title"): self.skip -= 1
        def handle_data(self, d):
            if not self.skip and d.strip(): out.append(" ".join(d.split()))
    p = P(convert_charrefs=True); p.feed(s)
    return list(dict.fromkeys(out))

def zahlen_en(x):
    """German number style -> English: 1.000 -> 1,000 and 3,6 -> 3.6; Mrd. -> bn; n. v. -> n/a"""
    x = re.sub(r"(\d)\.(\d{3})(?!\d)", "\\1\x00\\2", x)
    x = re.sub(r"(\d),(\d)", r"\1.\2", x).replace("\x00", ",")
    return x.replace(" Mrd.", " bn").replace("n. v.", "n/a")

if __name__ == "__main__":
    import os
    d = os.path.dirname(os.path.abspath(__file__))
    en = json.load(open(f"{d}/en.json", encoding="utf-8"))
    gleich = set(json.load(open(f"{d}/gleich.json", encoding="utf-8")))   # names that stay the same in English
    fehlt = [f for f in fragmente(open(f"{d}/../nvidia-roadmap.html", encoding="utf-8").read()) if f not in en and f not in gleich and zahlen_en(f) == f
             and re.search(r"[a-zäöü]{3,}", f)]
    print("\n".join(fehlt) or "complete"); sys.exit(1 if fehlt else 0)
