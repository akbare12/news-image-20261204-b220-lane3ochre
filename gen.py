#!/usr/bin/env python3
"""Render entry.png: Friday 4 Dec 2026 world front page, ochre lane."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W, H = 2600, 2000
CREAM = (247, 240, 221); INK = (32, 26, 18); OCHRE = (196, 128, 18)
OCHRE_D = (146, 90, 8); BROWN = (58, 38, 16); RED = (172, 38, 28)
TEAL = (18, 92, 102); NAVY = (22, 44, 74); PAPER = (255, 251, 240)
GREY = (96, 86, 70); GOLD = (232, 178, 62); SEA = (24, 96, 118)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
def B(s): return F("DejaVuSans-Bold.ttf", s)
def R(s): return F("DejaVuSans.ttf", s)
def S(s): return F("DejaVuSerif-Bold.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")

def rect(x, y, x2, y2, fill, outline=None, w=2, r=0):
    if r: d.rounded_rectangle([x, y, x2, y2], r, fill=fill, outline=outline, width=w)
    else: d.rectangle([x, y, x2, y2], fill=fill, outline=outline, width=w)

def txt(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def para(x, y, s, font, width, fill=INK, lh=None, max_lines=9):
    lh = lh or int(font.size * 1.18)
    for i, ln in enumerate(wrap(s, font, width)[:max_lines]):
        txt(x, y + i * lh, ln, font, fill)
    return y + min(len(wrap(s, font, width)), max_lines) * lh

# ---- top numbers strip ----
rect(0, 0, W, 58, BROWN)
nums = "64 PAPUA TOLL  |  5 DEAD SAROV  |  -6,000 US PAYROLL  |  6.00% RBI REPO  |  ~$51,100 BTC FRI  |  ~$50B OPENAI  |  23 YRS YOON  |  8,700T SUB  |  3 TANKERS = CLAIM"
txt(W // 2, 29, nums, B(27), (255, 238, 196), "ma")

# ---- ochre masthead, big date left ----
rect(0, 58, W, 272, OCHRE)
rect(0, 262, W, 272, BROWN)
txt(42, 78, "FRIDAY", B(54), (255, 246, 220))
txt(40, 128, "4 DEC 2026", B(96), (255, 251, 238))
txt(680, 88, "THE WORLD", S(84), INK)
txt(682, 180, "IN ONE PAGE", S(84), INK)
txt(1400, 96, "41 verified stories", B(42), BROWN)
txt(1402, 150, "13 leads + 28 also", R(36), BROWN)
txt(1402, 200, "Every number dated.", B(34), (255, 246, 220))

# ---- ticker middle ----
rect(0, 272, 2026, 336, INK)
txt(42, 304, "TICKER  BTC ~$51,100 Fri snapshot  ·  Brent ~$93  ·  Gold ~$3,735/oz  ·  Sensex 83,796.94 +0.52%  ·  STOXX 654.91 -0.25%", B(28), GOLD, "lm")

# ---- map top right ----
mx, my, mx2, my2 = 2042, 74, 2564, 502
rect(mx, my, mx2, my2, NAVY, GOLD, 4, 14)
txt(mx + 22, my + 14, "WHERE FRIDAY HAPPENED", B(27), GOLD)
for gx in range(mx + 40, mx2 - 20, 72): d.line([gx, my + 58, gx, my2 - 18], fill=(70, 104, 140), width=1)
for gy in range(my + 84, my2 - 18, 62): d.line([mx + 18, gy, mx2 - 18, gy], fill=(70, 104, 140), width=1)
land = [(mx+52,190),(mx+122,150),(mx+172,205),(mx+150,300),(mx+205,355),(mx+275,320),(mx+292,215),(mx+362,170),(mx+448,205),(mx+492,300),(mx+430,390),(mx+332,375),(mx+252,430),(mx+172,420),(mx+98,365),(mx+56,290)]
d.polygon(land, fill=(74, 128, 92), outline=(150, 205, 160))
pins = [("PAPUA", mx+398, 428), ("SAROV", mx+262, 196), ("UKRAINE", mx+196, 232),
        ("GAZA", mx+224, 292), ("HORMUZ", mx+290, 318), ("INDIA", mx+362, 342),
        ("KOREA", mx+408, 262), ("RIYADH", mx+256, 352)]
for label, px, py in pins:
    d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED, outline=(255,255,255), width=3)
    txt(px + 16, py - 13, label, B(21), (255, 244, 210))
txt(mx + 22, my2 - 42, "Pins = lead-story places, not to scale.", R(20), (190, 214, 235))

# ---- 13 lead cards, left ----
CARDS = [
 ("1 · INDONESIA / PAPUA", "62 dead in Papua + 2 in Kendari = 64 in the series; 69 injured, 11,111 displaced, 39 dead in Wamena. Main unrest was 1-2 Dec, announced Fri.", "Reuters · AP — OFFICIAL", RED),
 ("2 · RUSSIA / SAROV", "5 staff dead at nuclear-weapons centre. Thu night 3 Dec blast, disclosed Fri: gunpowder self-detonated in conventional ammo unit; radiation normal, fire out.", "Reuters · AP — OFFICIAL", NAVY),
 ("3 · UKRAINE / WAR", "Ukraine says it struck Sverdlov explosives plant, Dzerzhinsk, overnight into Fri; targets incl. 53rd GRAU Arsenal. Governor: 2 industrial sites drone-damaged.", "Reuters · Ukraine General Staff — REPORTED", TEAL),
 ("4 · GAZA / AID", "Winter Emergency Committee Fri: displacement sites are \u201cdisaster zones\u201d, move to higher ground. 22,500 tents flooded/damaged (Thu); boy, 5, drowned Wed.", "Anadolu · ANTARA — REPORTED", TEAL),
 ("5 · IRAN / HORMUZ", "IRGC CLAIMS 3 tankers hit mines overnight, burned: 2 north of Khasab, 1 near Musandam. No names/casualties; unverified. Distinct from 1 + 3 Dec claims.", "AP · Arab News — CLAIM", RED),
 ("6 · RUSSIA v UK/FRANCE", "Transcript row grew Fri: UK envoy Nigel Casey told Russia MFA text is fake; France summoned senior Russian official, Paris. Burnham-Macron call alleged 16 Oct.", "Reuters · AP — CONFIRMED", NAVY),
 ("7 · UNITED STATES / JOBS", "November payroll fell 6,000 vs Reuters forecast +90,000. Unemployment eased 4.1% to 4.0% as the workforce shrank. October revised to +144,000.", "Reuters · BLS — OFFICIAL", OCHRE_D),
 ("8 · INDIA / RATES", "RBI raised repo rate 50bp Fri, 5.50% to 6.00%, MPC vote 5-1. October retail inflation 6.09%, above the 6% upper tolerance. Stance: calibrated tightening.", "RBI · Reuters — OFFICIAL", OCHRE_D),
 ("9 · MARKETS / CRYPTO", "Bitcoin tested $50,000 Fri, around $51,100, lowest since Aug 2024 (CoinDesk). US spot Bitcoin ETFs lost $715.6m Thu. Friday snapshot, not a close.", "CoinDesk · Reuters — TODAY", BROWN),
 ("10 · TECH / OPENAI", "WSJ Fri: annual revenue to end-Nov about $50B, flat about two months, near 20% below Q4 internal target. AI/chip shares pressured; Nvidia about -4% early.", "WSJ · Investopedia — REPORTED", NAVY),
 ("11 · SOUTH KOREA / COURTS", "Seoul appeals Fri cut Yoon Suk Yeol 30 to 23 years: North Korea drone / 2024 martial-law pretext case. Kim Yong-hyun 23 years; Yeo In-hyung 10.", "Reuters · Yonhap — CONFIRMED", TEAL),
 ("12 · NORTH KOREA / SUB", "S. Korean military intelligence Fri: exterior of N. Korea's first nuclear-powered submarine, said 8,700 tons, final construction. Reactor fitted? Unclear.", "Reuters · Yonhap — REPORTED", NAVY),
 ("13 · SAUDI / HOUTHI", "Saudi air defence intercepted a Houthi cruise missile toward Riyadh Fri, second straight night. Debris that injured four people was Thursday, not Friday.", "Al Jazeera · Gulf News/SPA — REPORTED", RED),
]
cx, cy, cw, ch, gap = 36, 356, 628, 150, 14
for i, (head, body, src, col) in enumerate(CARDS):
    col_i, row_i = i % 2, i // 2
    x = cx + col_i * (cw + gap); y = cy + row_i * (ch + gap)
    if i == 12: x, cw_i = cx, cw * 2 + gap
    else: cw_i = cw
    rect(x, y, x + cw_i, y + ch, PAPER, (206, 188, 150), 2, 10)
    rect(x, y, x + 14, y + ch, col)
    txt(x + 28, y + 10, head, B(27), col)
    para(x + 28, y + 46, body, R(21), cw_i - 48, INK, 25, 3)
    txt(x + 28, y + ch - 30, src, B(19), GREY)

# ---- hero right-middle: Hormuz claim scene ----
hx, hy, hx2, hy2 = 1336, 522, 2564, 1018
rect(hx, hy, hx2, hy2, (16, 62, 84), GOLD, 4, 14)
for i in range(9):
    yy = hy + 150 + i * 38
    d.line([hx + 18, yy, hx2 - 18, yy + (14 if i % 2 else -10)], fill=(42, 128, 150), width=5)
txt(hx + 30, hy + 22, "HERO · STRAIT OF HORMUZ", B(30), GOLD)
para(hx + 30, hy + 62, "IRGC CLAIMS 3 TANKERS HIT MINES AND BURNED", B(52), 900, (255, 250, 235), 58, 2)
rect(hx2 - 252, hy + 24, hx2 - 28, hy + 92, RED, (255,255,255), 3, 10)
txt(hx2 - 140, hy + 58, "CLAIM", B(44), (255,255,255), "mm")
def tanker(tx, ty, scale, label):
    d.polygon([(tx, ty), (tx + 300*scale, ty), (tx + 262*scale, ty + 52*scale), (tx + 38*scale, ty + 52*scale)], fill=(24,24,28), outline=(255,220,150))
    rect(tx + 208*scale, ty - 62*scale, tx + 258*scale, ty, (238,232,216), None)
    for fx in range(3):
        bx = tx + (52 + fx * 58) * scale
        d.polygon([(bx, ty - 8), (bx + 22*scale, ty - 96*scale), (bx + 44*scale, ty - 8)], fill=(240, 120, 24))
        d.polygon([(bx + 10*scale, ty - 8), (bx + 22*scale, ty - 58*scale), (bx + 34*scale, ty - 8)], fill=GOLD)
    txt(tx + 150*scale, ty + 66*scale, label, B(23), (220, 242, 250), "ma")
tanker(hx + 70, hy + 292, 1.0, "2 NORTH OF KHASAB")
tanker(hx + 500, hy + 326, 0.92, "NORTH OF KHASAB")
tanker(hx + 900, hy + 286, 0.98, "1 NEAR MUSANDAM")
for mxx, myy in [(hx+430, hy+392), (hx+840, hy+416), (hx+1140, hy+392)]:
    d.ellipse([mxx-24, myy-24, mxx+24, myy+24], fill=(18,18,20), outline=GOLD, width=4)
    for ang in range(0, 360, 45):
        import math; ex = mxx + 38*math.cos(math.radians(ang)); ey = myy + 38*math.sin(math.radians(ang))
        d.line([mxx, myy, ex, ey], fill=GOLD, width=5)
rect(hx + 24, hy2 - 86, hx2 - 24, hy2 - 20, (255, 246, 220), None, 0, 8)
txt(hx + 44, hy2 - 53, "No ship names or casualties given · NOT independently verified · AP · Arab News", B(24), RED, "lm")

# ---- right panel: Friday in numbers + labels ----
px, py, px2, py2 = 1336, 1038, 2564, 1472
rect(px, py, px2, py2, (255, 246, 224), OCHRE_D, 3, 14)
txt(px + 28, py + 18, "FRIDAY IN NUMBERS", B(38), OCHRE_D)
stats = [("64", "Papua series toll\n62 + 2 Kendari"), ("-6,000", "US Nov payroll\nforecast +90,000"),
         ("6.00%", "RBI repo rate\nfrom 5.50%, vote 5-1"), ("~$51,100", "Bitcoin Fri snapshot\ntested $50,000"),
         ("~$50B", "OpenAI annual rev.\nWSJ, to end-Nov"), ("23 YRS", "Yoon sentence\ncut from 30 years")]
for i, (big, small) in enumerate(stats):
    sx = px + 28 + (i % 3) * 400; sy = py + 82 + (i // 3) * 150
    rect(sx, sy, sx + 376, sy + 132, PAPER, (216, 196, 152), 2, 10)
    txt(sx + 18, sy + 12, big, B(46), RED if i in (0, 1, 3) else NAVY)
    for j, ln in enumerate(small.split("\n")): txt(sx + 18, sy + 70 + j * 27, ln, R(22), INK)
txt(px + 28, py + 398, "LABELS:  OFFICIAL = authority said it  ·  CLAIM = unverified  ·  REPORTED = media / one side", B(23), BROWN)

# ---- ALSO strip bottom: stories 14-41 ----
ALSO = [
 "14 OECD lifts global growth to 3.2% in 2026, 3.3% in 2027-28, out Fri — OECD · Reuters",
 "15 EU anti-subsidy: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs — Reuters · MLex",
 "16 Mercosur leaders in Montevideo Fri amid Milei-Lula tension, trade-route row — Reuters · CNA",
 "17 Abby Choi ex-husband + 2 ex-in-laws guilty in Hong Kong Fri, life prison — AP · BBC",
 "18 Ethiopia Fri: amended constitution effective 8 Dec; amendment Thu — Abay/Fana · Ethio/EBC",
 "19 France + UK lead Paris talks Fri, ~40 nations, Russia shadow fleet sanctions — Reuters · Le Monde",
 "20 Estonia FM Tsahkna interview Fri: shut Baltic to Russia if it attacks EU/NATO — RND/Spiegel · DW",
 "21 Kyiv mayor Fri mourning; sometimes 700 MW of 1,600 MW needed — Reuters · SRN News",
 "22 Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi, cause disputed — SANA · MEE",
 "23 Trump Fri: Putin not expected at G20 Florida 14-15 Dec; Russia sends senior official — AP · NY Post",
 "24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m, result open — Reuters · AP",
 "25 Japan weighs 5-yr defence \u00a570tn/$439B vs \u00a543tn now; undecided — Reuters · Traders Union",
 "26 France Fri backs EU Tesla assisted-driving approval ahead of 15 Dec vote — Reuters · CryptoBriefing",
 "27 Six EU public banks plan \u2265\u20ac500m defence-infrastructure funds, 2 in 2027? — Reuters · Euronext",
 "28 Tesla ships assisted-driving upgrade, some China models Fri; ready 2-6 wks — Reuters · CarNewsChina",
 "29 Kioxia files draft US listing; buyback up to 25% of shares, \u00a52.2tn, Fri — Reuters · Morningstar",
 "30 AirAsia Fri: mandatory carbon surcharge RM2-RM15 intl. from 15 Jan — Reuters · AFP",
 "31 Sensex Fri +429.57 / +0.52% to 83,796.94; Nifty +50.40 to 25,698.90 — Hindu BL · TradeBrains",
 "32 Europe shares open weaker Fri: STOXX 600 -0.25% to 654.91, 08:00 GMT — Reuters · Sharecast",
 "33 Brent ~$93, gold ~$3,735/oz in Fri snapshot; US-Iran tension, safe haven — Moneycontrol · Hindu BL",
 "34 Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC · F1i",
 "35 Real Madrid Fri extends captain Fede Valverde contract to 30 June 2031 — Real Madrid · Reuters",
 "36 Andhra 204/5 beat Punjab 203/8 by 5 wkts Fri; first Syed Mushtaq Ali final — IANS · UniqueScores",
 "37 BCCI Fri: KL Rahul replaces Iyer as India ODI vice-captain v Sri Lanka 13-27 Dec — Reuters · ESPNCricinfo",
 "38 Captain Amarinder Singh quits BJP, returns to Congress Fri after 5 years — Hindu BL · Devdiscourse",
 "39 Esther Wanja Muthoni home Kenya with baby Fri; 100-lash verdict annulled 28 Nov — People Daily · PS office",
 "40 M5.3 quake 12:47 UTC Fri, 113 km NW Lata, Solomon Is., 10 km deep — USGS via ET · Earth Alerts",
 "41 Baroda beat Vidarbha 7 wkts, 167/3 chasing 162 Fri; final v Andhra Sun — Hollywoodbets · TechWordNews",
]
ax, ay, ax2, ay2 = 36, 1496, 1976, 1936
rect(ax, ay, ax2, ay2, PAPER, OCHRE_D, 3, 12)
rect(ax, ay, ax2, ay + 52, OCHRE)
txt(ax + 24, ay + 26, "ALSO FRIDAY · STORIES 14-41 · ONE LINE EACH, SOURCE ON EVERY LINE", B(28), (255, 250, 235), "lm")
for i, line in enumerate(ALSO):
    col_i, row_i = i // 14, i % 14
    x = ax + 24 + col_i * 964; y = ay + 66 + row_i * 27
    txt(x, y, line, R(17), INK)
    if row_i < 13: d.line([x, y + 24, x + 938, y + 24], fill=(232, 220, 192), width=1)

# ---- DATE CHECK bottom right: quarantine ----
dx, dy, dx2, dy2 = 1996, 1496, 2564, 1936
rect(dx, dy, dx2, dy2, BROWN, GOLD, 3, 12)
txt(dx + 24, dy + 16, "DATE CHECK", B(40), GOLD)
txt(dx + 24, dy + 64, "NOT Friday news — do not date-shift:", B(23), (255, 240, 205))
checks = [
 "1-tanker Hormuz claim = Thu 3 Dec",
 "  (3-tanker claim also seen 1 Dec)",
 "Houthi debris injuring 4 = Thu",
 "Gaza 22,500 tents announced Thu;",
 "  drowned child died Wed 2 Dec",
 "Sarov blast Thu night, told Fri",
 "Ethiopia amendment passed Thu;",
 "  proclamation was Friday",
 "Syrian officers died Thu;",
 "  bodies arrived Friday",
 "Kyiv mall attack, 4 dead = Thu",
 "WMO El Ni\u00f1o warning = Thu",
 "UBS 3,302 billionaires = Thu",
]
for i, ln in enumerate(checks):
    txt(dx + 24, dy + 100 + i * 26, ("\u2022 " + ln) if not ln.startswith(" ") else ln, R(23), (255, 248, 230))

rect(0, 1952, W, H, BROWN)
txt(42, 1976, "Sources on every story · Two-source verified pool · Friday 4 December 2026 · Claims labelled, old dates kept old", B(26), (255, 238, 196), "lm")
txt(W - 42, 1976, "41 / 41", B(30), GOLD, "rm")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, img.size)
