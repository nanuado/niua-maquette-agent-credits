#!/usr/bin/env python3
"""Contrôle maquette Niua : blur, alt, images uniques, viewport, titre."""
import re, sys, pathlib
def check(html):
    errs=[]
    if re.search(r"backdrop-filter\s*:\s*[^;}]*blur", html, re.I): errs.append("backdrop blur interdit (fond flou)")
    if 'name="viewport"' not in html: errs.append("viewport mobile manquant")
    if not re.search(r"<title>.+?</title>", html, re.S|re.I): errs.append("titre manquant")
    imgs=re.findall(r"<img\b[^>]*>", html, re.I)
    srcs=[]
    for tag in imgs:
        m=re.search(r'src="([^"]+)"', tag); a=re.search(r'alt="([^"]*)"', tag)
        if m: srcs.append(m.group(1)[:120])
        if not a or not a.group(1).strip(): errs.append("image sans alt: "+tag[:80])
    if len(srcs)!=len(set(srcs)): errs.append("images en doublon (même src)")
    return errs
if __name__=="__main__":
    html=pathlib.Path(sys.argv[1]).read_text(encoding="utf-8",errors="ignore")
    errs=check(html)
    print("\n".join(errs) if errs else "OK maquette: aucun défaut bloquant")
    sys.exit(1 if errs else 0)
