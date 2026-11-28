"""Schaubild "Wo lawful-good ansetzt": Anforderungen von außen, Strategie, Betrieb.

  python einordnung.py <ausgabe> <font-ordner|-> <logo-ordner>
  EMBED_FONTS=0 ...   # ohne eingebettete Schrift (Satoshi muss installiert sein)
  node render.js <svg-ordner> <png-ordner>

Texte in TXT, Farben (DECAID CI V3, Theme D) in THEME, Status der Module in MODULES.
"""
import base64, os, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FONTS = Path(sys.argv[2]); LOGOS = Path(sys.argv[3])
b64 = lambda p: base64.b64encode(Path(p).read_bytes()).decode()
FONTCSS = "" if os.environ.get("EMBED_FONTS") == "0" else "".join(
    f"@font-face{{font-family:'Satoshi';font-weight:{w};src:url(data:font/woff2;base64,{b64(FONTS/f'satoshi-{w}.woff2')}) format('woff2');}}"
    for w in (500, 700, 900))
LOGO = {"weiss": b64(LOGOS/"DECAID_Logo_weiß.svg"), "schwarz": b64(LOGOS/"DECAID_Logo_schwarz.svg")}

THEME = {
 "light": dict(bg="#ffffff", card="#f7f5fa", band="#ede8f4", line="#0d0d0d", text="#121212", sub="#3a3a3a",
               mute="#6b6b6b", accent="#1d6091", fill="#2a81bb", on="#ffffff", logo="schwarz", op=".14", op_band="1"),
 "dark":  dict(bg="#020203", card="#1d1d1f", band="#121212", line="#ffffff", text="#ffffff", sub="#f0efe8",
               mute="#999999", accent="#2a81bb", fill="#2a81bb", on="#ffffff", logo="weiss", op=".18", op_band="1"),
}

# (Frage, Modul, Detail, Status) – Status: "repo" oder "planned"
TXT = {
 "de": dict(
   title="Wo lawful-good ansetzt",
   lead="Von den Anforderungen bis zum Alltag. Der Schwerpunkt liegt im Betrieb.",
   repo="im Repo", planned="geplant", outside="nicht im Repo",
   l1="Von außen", l1q="Was gilt für uns?",
   l1t=["EU AI Act · DSGVO · IT-Sicherheitsrecht · Urheberrecht · Betriebsverfassung",
        "Kunden- und Branchenanforderungen · Normen und Rahmenwerke, z. B. ISO/IEC 42001, NIST AI RMF"],
   l1n="Herleitung im Whitepaper 1 auf decaid.ai · lawful-good verweist darauf, legt es nicht aus",
   a1="daraus werden Regeln",
   l2="Strategisch", l2q="Wozu verpflichten wir uns?",
   l2m=[("KI-Richtlinie", "Grundsätze, Schutzklassen, Freigabewege", "repo"),
        ("Rollen", "Wer entscheidet und trägt", "repo")],
   a2="daraus werden Aufgaben",
   l3="Operativ", l3q="Was tun wir jetzt?",
   l3m=[("Womit arbeiten wir?", "KI-Inventar und Toolfreigabe", "planned"),
        ("Darf der Use Case so?", "Vorprüfung EU AI Act", "repo"),
        ("Was dürfen Agenten?", "8 Level, 7 Kontrollen", "repo"),
        ("Wirkt es?", "Prüfkatalog G0 bis G5", "repo"),
        ("Was sehen Betroffene?", "Kennzeichnung", "repo")],
   l3b=("Bleibt es so?", "Trigger halten jeden Fall aktuell. An jedem Gate entscheidet ein Mensch.", "repo"),
   base_l="Fundament", base_q="Was trägt alles?",
   base=[("KI-Kompetenz", "Bildung und Fähigkeiten ausbauen (Art. 4)", "outside"),
         ("Bestehende Regelwerke", "Datenschutz, IT-Sicherheit, Betriebsvereinbarungen", "outside")],
   foot="Orientierung, keine Rechtsberatung · lawful-good by DECAID, CC BY 4.0"),
 "en": dict(
   title="Where lawful-good fits",
   lead="From requirements to daily work. The focus is on operations.",
   repo="in the repo", planned="planned", outside="not in the repo",
   l1="External", l1q="What applies to us?",
   l1t=["EU AI Act · GDPR · IT security law · copyright · works council law",
        "Customer and sector requirements · standards and frameworks, e.g. ISO/IEC 42001, NIST AI RMF"],
   l1n="Derived in white paper 1 on decaid.ai · lawful-good refers to them, it does not interpret them",
   a1="turned into rules",
   l2="Strategic", l2q="What do we commit to?",
   l2m=[("AI policy", "Principles, protection classes, approval paths", "repo"),
        ("Roles", "Who decides and is accountable", "repo")],
   a2="turned into tasks",
   l3="Operational", l3q="What do we do now?",
   l3m=[("What do we work with?", "AI inventory and tool approval", "planned"),
        ("Is the use case allowed?", "EU AI Act triage", "repo"),
        ("What may agents do?", "8 levels, 7 controls", "repo"),
        ("Does it work?", "Assessment gates G0 to G5", "repo"),
        ("What do people see?", "Labelling", "repo")],
   l3b=("Does it stay that way?", "Triggers keep every case up to date. A person decides at every gate.", "repo"),
   base_l="Foundation", base_q="What carries it all?",
   base=[("AI literacy", "Build knowledge and skills (Art. 4)", "outside"),
         ("Existing rules", "Data protection, IT security, works agreements", "outside")],
   foot="Orientation, not legal advice · lawful-good by DECAID, CC BY 4.0"),
}

def esc(s): return s.replace("&", "&amp;")

def chip(x, y, status, T, C):
    label = {"repo": T["repo"], "planned": T["planned"], "outside": T["outside"]}[status]
    w = 14 + len(label) * 9.6
    if status == "repo":
        return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="28" rx="14" fill="{C["fill"]}"/>'
                f'<text x="{x+w/2:.0f}" y="{y+19}" text-anchor="middle" font-weight="700" font-size="15" fill="{C["on"]}">{label}</text>\n')
    if status == "outside":
        return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="28" rx="14" fill="none" stroke="{C["mute"]}" stroke-width="1.5"/>'
                f'<text x="{x+w/2:.0f}" y="{y+19}" text-anchor="middle" font-weight="700" font-size="15" fill="{C["mute"]}">{label}</text>\n')
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="28" rx="14" fill="none" stroke="{C["accent"]}" stroke-width="1.5" stroke-dasharray="4 4"/>'
            f'<text x="{x+w/2:.0f}" y="{y+19}" text-anchor="middle" font-weight="700" font-size="15" fill="{C["accent"]}">{label}</text>\n')

def person(x, y, c, s=1.0):
    return (f'<g fill="{c}"><circle cx="{x}" cy="{y-6*s:.1f}" r="{7*s:.1f}"/>'
            f'<path d="M{x-13*s:.1f},{y+15*s:.1f} a{13*s:.1f},{12*s:.1f} 0 0 1 {26*s:.1f},0 z"/></g>')

def down(x, y1, y2, label, C):
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-8}" stroke="{C["mute"]}" stroke-width="2.5" marker-end="url(#ar)"/>'
            f'<text x="{x+16}" y="{(y1+y2)/2+6:.0f}" font-weight="500" font-size="17" fill="{C["mute"]}">{label}</text>\n')

def diagram(lang, th):
    T, C = TXT[lang], THEME[th]
    W, H, X0, IW = 1600, 1300, 80, 1440
    s = [f'<!-- decaid-profil: web -->\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'role="img" aria-label="{T["title"]}"><title>{T["title"]}</title>'
         f'<style>{FONTCSS}text{{font-family:Satoshi,sans-serif;}}</style>\n'
         f'<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">'
         f'<path d="M0,0 L10,5 L0,10 z" fill="{C["mute"]}"/></marker></defs>\n'
         f'<rect width="{W}" height="{H}" fill="{C["bg"]}"/>\n']
    s.append(f'<text x="{X0}" y="104" font-weight="700" font-size="40" letter-spacing="-1" fill="{C["text"]}">{T["title"]}</text>\n')
    s.append(f'<text x="{X0}" y="146" font-weight="500" font-size="22" fill="{C["mute"]}">{T["lead"]}</text>\n')
    s.append(f'<image x="{W-X0-128}" y="76" height="32" width="128" href="data:image/svg+xml;base64,{LOGO[C["logo"]]}"/>\n')
    LW = 300  # Spalte für die Ebenen-Bezeichnung

    def band_label(y, name, q, big=False):
        return (f'<text x="{X0+28}" y="{y+52}" font-weight="900" font-size="{30 if big else 26}" letter-spacing="-.5" fill="{C["accent"] if big else C["text"]}">{name}</text>'
                f'<text x="{X0+28}" y="{y+84}" font-weight="500" font-size="19" fill="{C["mute"]}">{q}</text>\n')

    # Ebene 1: von außen
    y1, h1 = 190, 150
    s.append(f'<rect x="{X0}" y="{y1}" width="{IW}" height="{h1}" rx="18" fill="{C["card"]}" stroke="{C["line"]}" stroke-opacity="{C["op"]}"/>\n')
    s.append(band_label(y1, T["l1"], T["l1q"]))
    for k, line in enumerate(T["l1t"]):
        s.append(f'<text x="{X0+LW+20}" y="{y1+50+k*32}" font-weight="500" font-size="20" fill="{C["sub"]}">{esc(line)}</text>\n')
    s.append(f'<text x="{X0+LW+20}" y="{y1+124}" font-weight="500" font-size="16" fill="{C["mute"]}">{T["l1n"]}</text>\n')
    s.append(down(X0+LW+120, y1+h1+8, y1+h1+62, T["a1"], C))

    # Ebene 2: strategisch
    y2, h2 = y1+h1+70, 150
    s.append(f'<rect x="{X0}" y="{y2}" width="{IW}" height="{h2}" rx="18" fill="{C["card"]}" stroke="{C["line"]}" stroke-opacity="{C["op"]}"/>\n')
    s.append(band_label(y2, T["l2"], T["l2q"]))
    mw = (IW - LW - 20 - 24 - 24) / 2
    for i, (t, d, st) in enumerate(T["l2m"]):
        x = X0 + LW + 20 + i*(mw + 24)
        s.append(f'<rect x="{x:.0f}" y="{y2+22}" width="{mw:.0f}" height="{h2-44}" rx="14" fill="{C["bg"]}"/>')
        s.append(f'<text x="{x+22:.0f}" y="{y2+62}" font-weight="700" font-size="24" fill="{C["text"]}">{t}</text>')
        s.append(f'<text x="{x+22:.0f}" y="{y2+94}" font-weight="500" font-size="18" fill="{C["sub"]}">{d}</text>\n')
        s.append(chip(x + mw - 130, y2+40, st, T, C))
    s.append(down(X0+LW+120, y2+h2+8, y2+h2+62, T["a2"], C))

    # Ebene 3: operativ (Schwerpunkt)
    y3, h3 = y2+h2+70, 460
    s.append(f'<rect x="{X0}" y="{y3}" width="{IW}" height="{h3}" rx="22" fill="{C["band"]}" stroke="{C["fill"]}" stroke-width="3"/>\n')
    s.append(f'<text x="{X0+28}" y="{y3+54}" font-weight="900" font-size="32" letter-spacing="-.6" fill="{C["accent"]}">{T["l3"]}</text>'
             f'<text x="{X0+28+len(T["l3"])*19+18}" y="{y3+54}" font-weight="700" font-size="24" fill="{C["text"]}">{T["l3q"]}</text>\n')
    cw, gap = (IW - 56 - 4*20) / 5, 20
    cy, ch = y3+84, 240
    for i, (q, m, st) in enumerate(T["l3m"]):
        x = X0 + 28 + i*(cw + gap)
        dash = '' if st == "repo" else ' stroke-dasharray="7 6"'
        s.append(f'<rect x="{x:.0f}" y="{cy}" width="{cw:.0f}" height="{ch}" rx="16" fill="{C["card"]}" stroke="{C["fill"] if st != "repo" else C["line"]}" '
                 f'stroke-opacity="{1 if st != "repo" else C["op"]}" stroke-width="{2 if st != "repo" else 1}"{dash}/>')
        s.append(f'<text x="{x+20:.0f}" y="{cy+42}" font-weight="700" font-size="20" fill="{C["accent"]}">{i+1}</text>')
        words, lines, cur = q.split(), [], ""
        for w_ in words:
            if len(cur) + len(w_) + 1 > 20 and cur: lines.append(cur); cur = w_
            else: cur = (cur + " " + w_).strip()
        lines.append(cur)
        for k, l in enumerate(lines):
            s.append(f'<text x="{x+20:.0f}" y="{cy+82+k*28}" font-weight="700" font-size="22" fill="{C["text"]}">{l}</text>')
        mwords, mlines, cur = m.split(), [], ""
        for w_ in mwords:
            if len(cur) + len(w_) + 1 > 22 and cur: mlines.append(cur); cur = w_
            else: cur = (cur + " " + w_).strip()
        mlines.append(cur)
        base_y = cy + 82 + len(lines)*28 + 10
        for k, l in enumerate(mlines):
            s.append(f'<text x="{x+20:.0f}" y="{base_y+k*24}" font-weight="500" font-size="18" fill="{C["sub"]}">{l}</text>')
        s.append(chip(x + 20, cy + ch - 44, st, T, C))
        if i < 4:
            s.append(f'<line x1="{x+cw+3:.0f}" y1="{cy+ch/2}" x2="{x+cw+gap-3:.0f}" y2="{cy+ch/2}" stroke="{C["mute"]}" stroke-width="2" marker-end="url(#ar)"/>\n')
    by = cy + ch + 22; bh = 84
    q, d, st = T["l3b"]
    s.append(f'<rect x="{X0+28}" y="{by}" width="{IW-56}" height="{bh}" rx="16" fill="{C["fill"]}"/>')
    s.append(person(X0+64, by+bh/2, C["on"], 1.0))
    s.append(f'<text x="{X0+96}" y="{by+36}" font-weight="700" font-size="22" fill="{C["on"]}">{q}</text>')
    s.append(f'<text x="{X0+96}" y="{by+64}" font-weight="500" font-size="19" fill="{C["on"]}">{d}</text>\n')

    # Fundament: KI-Kompetenz und bestehende Regelwerke
    fy, fh = y3 + h3 + 24, 130
    s.append(f'<rect x="{X0}" y="{fy}" width="{IW}" height="{fh}" rx="18" fill="{C["card"]}" stroke="{C["line"]}" stroke-opacity="{C["op"]}"/>\n')
    s.append(band_label(fy, T["base_l"], T["base_q"]))
    bw = (IW - LW - 20 - 24 - 24) / 2
    for i, (t, d, st) in enumerate(T["base"]):
        x = X0 + LW + 20 + i*(bw + 24)
        s.append(f'<rect x="{x:.0f}" y="{fy+20}" width="{bw:.0f}" height="{fh-40}" rx="14" fill="{C["bg"]}"/>')
        s.append(f'<text x="{x+22:.0f}" y="{fy+58}" font-weight="700" font-size="22" fill="{C["accent"] if i == 0 else C["text"]}">{t}</text>')
        s.append(f'<text x="{x+22:.0f}" y="{fy+88}" font-weight="500" font-size="17" fill="{C["sub"]}">{d}</text>\n')
        s.append(chip(x + bw - 22 - (14 + len(T["outside"]) * 9.6), fy+36, st, T, C))
    s.append(f'<text x="{X0}" y="{H-30}" font-weight="500" font-size="16" fill="{C["mute"]}">{T["foot"]}</text>\n')
    s.append('</svg>\n')
    (OUT/f"einordnung-{lang}-{th}.svg").write_text("".join(s), "utf-8")

for lang in ("de", "en"):
    for th in ("light", "dark"):
        diagram(lang, th)
print("ok")
