#!/usr/bin/env python3
"""Build the 11 AETHERN SVG diagrams. Palette only: Obsidian #121212,
Mist #EAEAEA, Ice Blue #C8D8E4 (light ice tone), Ice Blue accent #7FB3D5.
Fonts: Archivo/Neue Haas Grotesk (display, ALL-CAPS, -3% tracking), IBM Plex Mono (technical).
No shadows, no gradients, no rounded container strokes.
The portal icon is the Ring: a thin hairline circle, stroke 0.06X,
outer diameter = cap-height X; in lockups it sits 0.5X left of the wordmark.
Violation red #B3402E is annotation only (misuse X marks), never a brand colour."""
import pathlib, math
OUT = pathlib.Path.home() / "workspace/brands/aethern/assets/img"
OUT.mkdir(parents=True, exist_ok=True)
INK="#121212"; PAPER="#EAEAEA"; ICE="#C8D8E4"; ACCENT="#7FB3D5"
MUT="#67707A"; FAINT="#9AA2AB"; LINE="#CFCFCF"; GREY="#B9BEC4"; GREY2="#D5D9DE"; GREY3="#8A939C"
RED="#B3402E"
DISP="Archivo, 'Neue Haas Grotesk', 'Helvetica Neue', Arial, sans-serif"
MONO="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace"

def svg(w,h,body,bg=PAPER):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<rect width="{w}" height="{h}" fill="{bg}"/>
{body}
</svg>
'''

def figlabel(x,y,txt):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="15" letter-spacing="2.5" fill="{ACCENT}">{esc(txt)}</text>'

def mono(x,y,s,size=16,fill=INK,anchor="start",ls="1.5",weight="400"):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>'

def disp(x,y,s,size=100,fill=INK,anchor="start",ls="-3",weight="700"):
    return f'<text x="{x}" y="{y}" font-family="{DISP}" font-size="{size}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>'

def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def ring(cx, cy, r, stroke=5, fill=INK):
    """Thin hairline circle portal. (cx, cy) = centre, r = outer radius."""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{fill}" stroke-width="{stroke}"/>'

def redx(x, y, w, h, sw=6):
    return (f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y+h}" stroke="{RED}" stroke-width="{sw}"/>'
            f'<line x1="{x+w}" y1="{y}" x2="{x}" y2="{y+h}" stroke="{RED}" stroke-width="{sw}"/>')

# ---- 02.1 ring-lockup 1600x500 ----
# X = cap-height = 122 (font 170). Ring diameter 122 (r=61), stroke 0.06X = 7, offset 0.5X = 61.
b=[]
b.append(figlabel(64,52,"FIG 02.1 — PRIMARY HORIZONTAL LOCKUP"))
b.append('<rect x="215" y="68" width="1187" height="366" fill="none" stroke="#9AA2AB" stroke-width="1" stroke-dasharray="6 5"/>')
b.append(mono(215,60,"CLEAR SPACE — 1 RING-DIAMETER",13,FAINT))
b.append(ring(398,251,61,7))
b.append(disp(520,312,"AETHERN",170).replace("<text ","<text textLength=\"760\" lengthAdjust=\"spacingAndGlyphs\" "))
b.append(f'<text x="1296" y="222" font-family="{MONO}" font-size="42" fill="{INK}">®</text>')
# 0.5X dimension between ring right edge (459) and wordmark left (520)
b.append(f'<line x1="459" y1="345" x2="520" y2="345" stroke="{ACCENT}" stroke-width="2"/><line x1="459" y1="339" x2="459" y2="351" stroke="{ACCENT}" stroke-width="2"/><line x1="520" y1="339" x2="520" y2="351" stroke="{ACCENT}" stroke-width="2"/>')
b.append(mono(490,372,"0.5X",15,ACCENT,"middle"))
# 1.0X vertical dimension left of ring (x=300, y 190-312)
b.append(f'<line x1="300" y1="190" x2="300" y2="312" stroke="{ACCENT}" stroke-width="2"/><line x1="294" y1="190" x2="306" y2="190" stroke="{ACCENT}" stroke-width="2"/><line x1="294" y1="312" x2="306" y2="312" stroke="{ACCENT}" stroke-width="2"/>')
b.append(f'<text x="278" y="251" font-family="{MONO}" font-size="15" letter-spacing="1.5" fill="{ACCENT}" text-anchor="middle" transform="rotate(-90 278 251)">1.0X = RING DIAMETER</text>')
b.append(mono(64,478,"RING 0.5X LEFT OF WORDMARK · OPTICALLY CENTRED TO CAP-CENTRE · STROKE 0.06X · MIN. 16 PX / 6 MM",13,MUT))
(OUT/"ring-lockup.svg").write_text(svg(1600,500,"\n".join(b)))

# ---- 02.2 ring-mantra-lockup 1600x420 ----
# X=82, font 114, ring diameter 82 (r=41), stroke 5, offset 41
b=[]
b.append(figlabel(64,52,"FIG 02.2 — MANTRA LOCKUP"))
b.append(ring(294,201,41,5))
b.append(disp(376,242,"AETHERN",114).replace("<text ","<text textLength=\"500\" lengthAdjust=\"spacingAndGlyphs\" "))
b.append(f'<text x="890" y="180" font-family="{MONO}" font-size="34" fill="{INK}">®</text>')
# divider: 2pt accent, full cap-height (cap top 160, baseline 242), x=940
b.append(f'<rect x="940" y="160" width="3" height="82" fill="{ACCENT}"/>')
b.append(mono(941,300,"2 PT",13,ACCENT,"middle"))
# mantra mono +14% tracking, font 44, letter-spacing 6.2
b.append(f'<text x="980" y="228" font-family="{MONO}" font-size="44" letter-spacing="6.2" fill="{INK}">WELDED.</text>')
b.append(mono(64,380,"DIVIDER FULL CAP-HEIGHT · 0.5X OFFSET · TERMINAL FULL STOP MANDATORY",13,MUT))
(OUT/"ring-mantra-lockup.svg").write_text(svg(1600,420,"\n".join(b)))

# ---- 02.3 misuse grid 1600x900, 3 panels ----
panels=[
 ("1 · RING FILLED — NO LONGER A PORTAL","filled"),
 ("2 · RING STRETCHED — NO LONGER A CIRCLE","stretch"),
 ("3 · RING RE-COLOURED ICE BLUE","recolour"),
]
b=[figlabel(64,52,"FIG 02.3 — LOCKUP MISUSE · THREE VIOLATIONS")]
pw,ph=480,560; ox,oy=64,88
for i,(cap,kind) in enumerate(panels):
    x=ox+i*(pw+16); y=oy
    b.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" fill="#F4F4F4" stroke="{INK}" stroke-width="1"/>')
    b.append(f'<rect x="{x}" y="{y}" width="72" height="10" fill="{ACCENT}"/>')
    cx,cy=x+pw//2, y+220
    if kind=="filled":
        b.append(f'<circle cx="{cx-70}" cy="{cy}" r="42" fill="{INK}"/>')
        b.append(f'<text x="{cx}" y="{cy+14}" font-family="{DISP}" font-size="44" letter-spacing="-1.3" font-weight="700" fill="{INK}">AETHERN</text>')
    elif kind=="stretch":
        b.append(f'<ellipse cx="{cx-70}" cy="{cy}" rx="62" ry="42" fill="none" stroke="{INK}" stroke-width="5"/>')
        b.append(f'<text x="{cx}" y="{cy+14}" font-family="{DISP}" font-size="44" letter-spacing="-1.3" font-weight="700" fill="{INK}">AETHERN</text>')
    elif kind=="recolour":
        b.append(ring(cx-70,cy,42,5,ACCENT))
        b.append(f'<text x="{cx}" y="{cy+14}" font-family="{DISP}" font-size="44" letter-spacing="-1.3" font-weight="700" fill="{ACCENT}">AETHERN</text>')
    b.append(redx(x+40, y+40, pw-80, ph-160, 6))
    b.append(mono(x+16,y+ph-18,cap.lower(),14,INK))
b.append(mono(64,700,"RED X MARKS A VIOLATION — RED IS ANNOTATION ONLY, NEVER A BRAND COLOUR",13,RED))
b.append(mono(64,860,"DO NOT FILL, TILT, STRETCH, DROP-SHADOW, OR RE-COLOUR THE RING · DO NOT USE IT AS A BULLET POINT",13,MUT))
(OUT/"lockup-misuse-grid.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 03.1 index-anatomy 1600x520 ----
b=[figlabel(64,52,"FIG 03.1 — BROADCAST INDEX BAR · ANATOMY")]
b.append(f'<line x1="300" y1="130" x2="300" y2="202" stroke="{ACCENT}" stroke-width="3"/>')
b.append(f'<line x1="1180" y1="130" x2="1180" y2="202" stroke="{ACCENT}" stroke-width="3"/>')
b.append(f'<line x1="300" y1="166" x2="1180" y2="166" stroke="{INK}" stroke-width="1"/>')
b.append(f'<text x="740" y="190" font-family="{MONO}" font-size="40" letter-spacing="7" fill="{INK}" text-anchor="middle">WELDED</text>')
b.append(mono(300,120,"2 PT",13,ACCENT,"middle"))
b.append(mono(1180,120,"2 PT",13,ACCENT,"middle"))
b.append(mono(740,110,"CAP-HEIGHT + 20%",13,MUT,"middle"))
b.append(f'<line x1="312" y1="230" x2="480" y2="230" stroke="{ACCENT}" stroke-width="1.5"/>')
b.append(mono(396,258,"0.5X MIN PADDING",13,ACCENT,"middle"))
b.append(f'<rect x="64" y="310" width="1472" height="64" fill="none" stroke="{INK}" stroke-width="1"/>')
b.append(f'<line x1="96" y1="326" x2="96" y2="358" stroke="{ACCENT}" stroke-width="3"/><line x1="1504" y1="326" x2="1504" y2="358" stroke="{ACCENT}" stroke-width="3"/>')
b.append(f'<text x="800" y="355" font-family="{MONO}" font-size="28" letter-spacing="5" fill="{INK}" text-anchor="middle">| 4,200 M · −8°C · OVERCAST |</text>')
b.append(mono(64,400,"CORRECT — ONE MEASUREMENT PER CLAIM",13,INK))
b.append(f'<rect x="64" y="424" width="1472" height="64" fill="none" stroke="{FAINT}" stroke-width="1"/>')
b.append(f'<line x1="96" y1="440" x2="96" y2="472" stroke="{ACCENT}" stroke-width="3"/><line x1="800" y1="440" x2="800" y2="472" stroke="{ACCENT}" stroke-width="3"/><line x1="1504" y1="440" x2="1504" y2="472" stroke="{ACCENT}" stroke-width="3"/>')
b.append(f'<text x="800" y="469" font-family="{MONO}" font-size="28" letter-spacing="5" fill="{MUT}" text-anchor="middle">| 4,200 M · −8°C · OVERCAST |</text>')
b.append(f'<line x1="120" y1="456" x2="1480" y2="456" stroke="{RED}" stroke-width="3"/>')
b.append(mono(64,512,"WRONG — INTRUSIVE TICK-MARK INSIDE THE BAR",13,RED))
(OUT/"index-anatomy.svg").write_text(svg(1600,520,"\n".join(b)))

# ---- 03.2 topographic-overlay 1600x900 ----
b=[figlabel(64,52,"FIG 03.2 — TOPOGRAPHIC OVERLAY · CONTOUR SPECIMEN")]
for k in range(9):
    y0=180+k*70
    pts=[]
    for x in range(64,1537,64):
        y=y0+38*math.sin((x/220)+k*0.9)+18*math.sin(x/97+k)
        pts.append(f"{x},{y:.0f}")
    d="M "+" L ".join(pts)
    b.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.12"/>')
for k in range(5):
    cx,cy=1150,650
    rx=120+k*55; ry=55+k*28
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.12"/>')
# masked clear field upper third: dashed circle diameter 180 (2 ring-diameters) at (800,300), ring inside
b.append(f'<circle cx="800" cy="300" r="90" fill="{PAPER}" stroke="{INK}" stroke-width="1" stroke-dasharray="5 4"/>')
b.append(ring(800,300,45,4))
b.append(mono(800,420,"CLEAR FIELD — 1 RING-DIAMETER",13,INK,"middle"))
b.append(mono(64,860,"0.5 PT OBSIDIAN HAIRLINES · 10–14% OPACITY · NO ISLAND SMALLER THAN A RING-DIAMETER · CONTOURS BEHIND TYPE",13,MUT))
(OUT/"topographic-overlay.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 04.1 type-specimen 1600x900 ----
rows=[
 ("H1 — 48 PT · −3% · ALL-CAPS","WELDED AT 4,200 METRES",64,INK),
 ("H2 — 24 PT · −3% · ALL-CAPS","MEASURED TO THE MILLIMETRE",40,INK),
 ("H3 — 14 PT · −1% · ALL-CAPS","FIELD RECORD 014",28,INK),
 ("LEDE — 11 PT · 0 · SENTENCE","To weld the wearer against high-altitude weather.",22,MUT),
 ("BODY — 9.5 PT · 0 · SENTENCE","The garment is the structure; the weld is the proof.",20,MUT),
 ("CAPTION — 7 PT · +2% · SENTENCE","| FIELD RECORD 014 | −8.0°C · 4,200 M · OVERCAST | 06:14",16,MUT),
]
b=[figlabel(64,52,"FIG 04.1 — TYPE SPECIMEN · DISPLAY LADDER")]
y=130
for ann,txt,size,fill in rows:
    b.append(disp(64,y,txt,size,fill))
    b.append(mono(1536,y,ann,13,MUT,"end"))
    y+= 95 if size>=40 else 62
b.append(f'<line x1="64" y1="640" x2="1536" y2="640" stroke="{INK}" stroke-width="1"/>')
b.append(mono(64,680,"PROHIBITED",15,ACCENT))
prohib=[
 ("Welded at 4,200 Metres","sentence case"),
 ("WELDED  AT  4,200 METRES","positive tracking"),
 ("WELDED AT 4,200 METRES™","wrong trademark"),
]
yy=730
for txt,note in prohib:
    b.append(f'<text x="64" y="{yy}" font-family="{DISP}" font-size="30" letter-spacing="-0.9" font-weight="700" fill="{MUT}">{txt}</text>')
    b.append(f'<line x1="64" y1="{yy-10}" x2="980" y2="{yy-10}" stroke="{ACCENT}" stroke-width="3"/>')
    b.append(mono(1020,yy,note.upper(),14,ACCENT))
    yy+=62
b.append(mono(64,880,"DISPLAY: NEUE HAAS GROTESK BOLD · TECHNICAL: IBM PLEX MONO · NUMBERS IN MONO",13,MUT))
(OUT/"type-specimen.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 05.1 volume-tiers 1600x700 ----
tiers=[
 ("LOW","90% PHOTOGRAPHY / 10% OBSIDIAN","LOOKBOOK",[(0.90,GREY),(0.10,INK)]),
 ("MEDIUM","60% MIST / 30% OBSIDIAN / 10% ICE BLUE #7FB3D5","COMMERCE",[(0.60,PAPER),(0.30,INK),(0.10,ACCENT)]),
 ("HIGH","80% ICE BLUE #7FB3D5 / 20% OBSIDIAN","ALERT",[(0.80,ACCENT),(0.20,INK)]),
]
b=[figlabel(64,52,"FIG 05.1 — COLOR & BRAND VOLUME · THREE TIERS")]
y=110
for name,ratio,ctx,segs in tiers:
    b.append(mono(64,y+28,name,20,INK))
    b.append(mono(64,y+58,ratio,14,MUT))
    b.append(mono(1536,y+28,ctx,14,MUT,"end"))
    x=64; bw=1472
    for frac,col in segs:
        w=bw*frac
        stroke = INK if col==PAPER else "none"
        b.append(f'<rect x="{x:.0f}" y="{y+72}" width="{w:.0f}" height="72" fill="{col}" stroke="{stroke}" stroke-width="1"/>')
        x+=w
    x=64
    for frac,col in segs:
        pct=int(round(frac*100))
        tc = INK if col in (ACCENT, PAPER) else PAPER
        if frac>=0.10:
            b.append(mono(x+12,y+118,f"{pct}%",16,tc))
        x+=bw*frac
    y+=200
b.append(mono(64,680,"VOLUME ESCALATES, IT DOES NOT BLEND — A HIGH-VOLUME ALERT BECOMES AN ICE BLUE PAGE",13,MUT))
(OUT/"volume-tiers.svg").write_text(svg(1600,700,"\n".join(b)))

# ---- 06.2 zdepth-framing 1600x900 ----
b=[figlabel(64,52,"FIG 06.2 — Z-DEPTH FRAMING · THREE PLANES")]
b.append(f'<path d="M64 300 L400 240 L700 290 L1000 230 L1300 285 L1536 250 L1536 900 L64 900 Z" fill="#E2E6E9"/>')
b.append(f'<path d="M64 300 L400 240 L700 290 L1000 230 L1300 285 L1536 250" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(mono(1536,280,"BACKGROUND: RIDGE + MIST SKY",13,MUT,"end"))
b.append(f'<rect x="700" y="330" width="200" height="360" fill="{GREY2}"/>')
b.append(f'<circle cx="800" cy="300" r="42" fill="{GREY2}"/>')
b.append(f'<rect x="730" y="380" width="140" height="180" fill="{GREY}"/>')
b.append(mono(800,620,"MIDGROUND — SUBJECT, SHARP",13,INK,"middle"))
# ring portal encircling midground shoulders: diameter 180, centre (800,430)
b.append(ring(800,430,90,5))
b.append(mono(980,430,"RING DIAMETER = 1.0X",14,INK))
b.append(f'<line x1="900" y1="430" x2="970" y2="430" stroke="{INK}" stroke-width="1"/>')
b.append(f'<path d="M64 700 L300 640 L520 690 L760 630 L1020 690 L1240 640 L1536 700 L1536 900 L64 900 Z" fill="{GREY3}"/>')
b.append(f'<path d="M64 700 L300 640 L520 690 L760 630 L1020 690 L1240 640 L1536 700" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(mono(64,760,"FOREGROUND — RIDGE, OUT OF FOCUS",13,PAPER))
b.append(mono(64,790,"FOREGROUND ≥ 18% OF FRAME",13,PAPER))
b.append(mono(64,880,"RING APPLIED IN-CAMERA AS FRAMING REFERENCE, REPLACED IN POST AT 0.5X OFFSET",13,MUT))
(OUT/"zdepth-framing.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 07.1 storyboard 1600x700 ----
b=[figlabel(64,52,"FIG 07.1 — INDEX GLIDE · STORYBOARD")]
b.append(f'<path d="M120 120 C 400 120, 520 180, 1480 180" fill="none" stroke="{ACCENT}" stroke-width="2"/>')
b.append(mono(120,100,"CUBIC-BEZIER(.22, .61, .36, 1) — FRICTION, NOT SPRING",13,ACCENT))
b.append(mono(1536,100,"MIN VELOCITY 4% · NEVER 0",13,INK,"end"))
positions=[40,95,155,200,230,245]
for i,pos in enumerate(positions):
    x=64+i*248
    b.append(f'<rect x="{x}" y="220" width="224" height="280" fill="#F4F4F4" stroke="{INK}" stroke-width="1"/>')
    b.append(f'<line x1="{x+24}" y1="360" x2="{x+200}" y2="360" stroke="{INK}" stroke-width="1"/>')
    tx=x+pos
    b.append(f'<rect x="{tx-2}" y="320" width="4" height="80" fill="{ACCENT}"/>')
    b.append(mono(x+112,540,f"FRAME {i+1}",14,INK,"middle"))
    b.append(mono(x+112,566,f"X +{pos}",12,MUT,"middle"))
    if i==5:
        b.append(f'<rect x="{x+224}" y="220" width="8" height="280" fill="{ACCENT}"/>')
        b.append(mono(x+224,200,"LOOP SEAM",12,ACCENT,"middle"))
b.append(mono(64,640,"X-AXIS ONLY · 2.4 S PER SCREEN WIDTH · SEAMLESS LOOP, NO VISIBLE RESET",13,MUT))
b.append(mono(64,670,"TICK WEIGHT 2 PT, ICE BLUE #7FB3D5, NO GLOW",13,MUT))
(OUT/"index-glide-storyboard.svg").write_text(svg(1600,700,"\n".join(b)))

# ---- 08.1 labels-exploded 1600x1100 ----
b=[figlabel(64,52,"FIG 08.1 — APPAREL & LABELING · EXPLODED VIEW")]
b.append(f'<path d="M650 120 L760 120 L800 90 L840 120 L950 120 L1040 190 L990 260 L950 240 L950 420 L650 420 L650 240 L610 260 L560 190 Z" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(mono(800,470,"GARMENT — 3-LAYER WELDED SHELL · ZERO STITCH",13,MUT,"middle"))
b.append(f'<line x1="700" y1="180" x2="420" y2="540" stroke="{INK}" stroke-width="1" stroke-dasharray="4 4"/>')
b.append(f'<line x1="800" y1="420" x2="800" y2="540" stroke="{INK}" stroke-width="1" stroke-dasharray="4 4"/>')
b.append(f'<line x1="920" y1="400" x2="1180" y2="540" stroke="{INK}" stroke-width="1" stroke-dasharray="4 4"/>')
# (a) tagless heat-transfer
b.append(mono(64,580,"(A) TAGLESS HEAT-TRANSFER NECK PRINT",15,INK))
b.append(f'<rect x="64" y="600" width="440" height="180" fill="{INK}"/>')
lines=["WASH COLD. DO NOT COMPROMISE THE WELD.","WELDED AT 4,200 METRES.","3-LAYER. ULTRASONIC WELD. ZERO STITCH.","MADE FOR THE RIDGE, NOT THE LOBBY."]
for j,ln in enumerate(lines):
    b.append(f'<text x="84" y="{640+j*32}" font-family="{MONO}" font-size="14" letter-spacing="0.8" fill="{PAPER}">{esc(ln)}</text>')
b.append(mono(64,820,"6 PT MONO · +4% · 30 MM BELOW COLLAR SEAM · 4 LINES MAX.",13,MUT))
# (b) ultrasonic hem badge
b.append(mono(580,580,"(B) ULTRASONIC HEM BADGE — 12 × 12 MM",15,INK))
b.append(f'<rect x="580" y="600" width="180" height="180" fill="{ACCENT}"/>')
b.append(ring(670,690,36,3,PAPER))
b.append(mono(580,820,"ICE BLUE #7FB3D5 GROUND · 6 MM MIST RING",13,MUT))
b.append(mono(580,850,"BOTTOM LEFT HEM · 25 MM FROM SIDE SEAM",13,MUT))
# (c) welded seam detail
b.append(mono(1096,580,"(C) WELDED SEAM — 8 MM WELD LAND",15,INK))
b.append(f'<rect x="1096" y="600" width="440" height="70" fill="{GREY2}"/>')
b.append(f'<rect x="1096" y="690" width="440" height="90" fill="{ACCENT}"/>')
b.append(f'<rect x="1096" y="670" width="440" height="20" fill="{INK}"/>')
b.append(mono(1316,745,"WELD LAND 8 MM",14,INK,"middle"))
b.append(mono(1096,820,"ULTRASONIC BOND · FULL PERIMETER · ZERO STITCH",13,MUT))
b.append(mono(1096,850,"NO NEEDLE · NO THREAD · NO HOLES",13,MUT))
b.append(f'<line x1="64" y1="900" x2="1536" y2="900" stroke="{INK}" stroke-width="1"/>')
b.append(mono(64,940,"HARDWARE: MATTE OBSIDIAN ANODISED · NO VISIBLE BRANDING ABOVE 8 MM",13,MUT))
b.append(mono(64,970,"QUALITY GATE: NECK PRINT CENTRED ±1 MM · HEM RING ROUND AT 0.4 MM HAIRLINE · NO THREAD TAIL",13,MUT))
b.append(mono(64,1040,"CARE: WASH COLD · LINE DRY · NO SOFTENER",13,MUT))
(OUT/"labels-exploded.svg").write_text(svg(1600,1100,"\n".join(b)))

# ---- 09.1 cobrand-lockup 1600x700 ----
b=[figlabel(64,52,"FIG 09.1 — CO-BRAND LOCKUP")]
b.append(mono(64,120,"CORRECT — HORIZONTAL",14,INK))
b.append(ring(115,189,35,3))
b.append(disp(170,222,"AETHERN",96).replace("<text ","<text textLength=\"480\" lengthAdjust=\"spacingAndGlyphs\" "))
b.append(f'<text x="662" y="180" font-family="{MONO}" font-size="28" fill="{INK}">®</text>')
b.append(f'<rect x="700" y="145" width="2" height="90" fill="{INK}"/>')
b.append(mono(701,270,"1 PT · 1 RING-DIAMETER",12,MUT,"middle"))
b.append(f'<rect x="740" y="160" width="70" height="70" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(disp(830,215,"PARTNER",64))
b.append(mono(64,320,"AETHERN AT 1.2X · PARTNER AT 1.0X · AETHERN FIRST, ALWAYS",13,MUT))
# stacked variant (allowed)
b.append(mono(64,380,"STACKED VARIANT — AETHERN TOP",14,INK))
b.append(ring(88,422,24,3))
b.append(disp(130,446,"AETHERN",64))
b.append(f'<line x1="64" y1="480" x2="500" y2="480" stroke="{INK}" stroke-width="1"/>')
b.append(f'<rect x="64" y="510" width="48" height="48" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(disp(130,544,"PARTNER",48))
# equal sizing prohibited
b.append(mono(900,380,"EQUAL SIZING — PROHIBITED",14,RED))
b.append(ring(924,422,24,3))
b.append(disp(960,446,"AETHERN",48))
b.append(f'<rect x="1300" y="410" width="40" height="40" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(disp(1350,444,"PARTNER",48))
b.append(f'<line x1="880" y1="400" x2="1536" y2="580" stroke="{RED}" stroke-width="4"/>')
b.append(mono(900,620,"PROHIBITED — EQUAL SIZING",14,RED))
b.append(mono(64,680,"MIN. WIDTH 120 PX DIGITAL / 40 MM PRINT · CLEAR SPACE 1 RING-DIAMETER AROUND COMPOSITE",13,MUT))
(OUT/"cobrand-lockup.svg").write_text(svg(1600,700,"\n".join(b)))

print("wrote", len(list(OUT.glob('*.svg'))), "svgs")
for p in sorted(OUT.glob('*.svg')):
    print(p.name, p.stat().st_size)
