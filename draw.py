#!/usr/bin/env python3
"""Render the 4 December 2026 world-news front page (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "entry.png")

INK = (18, 18, 18)
RED = (178, 24, 24)
DRED = (140, 16, 16)
PAPER = (252, 250, 244)
CARD = (255, 255, 255)
LINE = (200, 196, 186)
MUT = (90, 88, 82)
LIGHT = (238, 235, 226)
SEA = (214, 226, 232)
LAND = (206, 214, 196)
GOLD = (146, 104, 12)

def F(name, size):
    return ImageFont.truetype(os.path.join(BASE, "fonts", name), size)

REG = lambda s: F("GoogleSans-Regular.ttf", s)
MED = lambda s: F("GoogleSans-Medium.ttf", s)
SEMI = lambda s: F("GoogleSans-SemiBold.ttf", s)
BOLD = lambda s: F("GoogleSans-Bold.ttf", s)

def wrap(d, text, font, max_w, max_lines=None):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
            if max_lines and len(lines) >= max_lines:
                break
    if cur and (not max_lines or len(lines) < max_lines):
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
    return lines

def text(d, x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def para(d, x, y, s, font, max_w, lh, fill=INK, max_lines=None):
    lines = wrap(d, s, font, max_w, max_lines)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + len(lines) * lh

def tag_chip(d, x, y, tag):
    # small verification tag, right-aligned text in a thin box
    f = BOLD(9)
    w = int(d.textlength(tag, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=3, outline=RED, width=1)
    d.text((x + 5, y + 2), tag, font=f, fill=RED)
    return w

def banner(d, x, y, w, num, label):
    d.rectangle([x, y, x + w, y + 20], fill=RED)
    d.text((x + 8, y + 3), str(num), font=BOLD(13), fill=(255, 255, 255))
    d.text((x + 30, y + 4), label, font=BOLD(11), fill=(255, 255, 255))

def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 20
    CW = W - 2 * MX  # 984

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 46], fill=INK)
    d.text((MX, 10), "THE WORLD IN ONE DAY", font=BOLD(24), fill=(255, 255, 255))
    d.text((W - MX, 16), "34 STORIES  ·  10 REGIONS", font=MED(13),
           fill=(220, 218, 210), anchor="ra")
    # giant date
    d.text((MX, 52), "FRIDAY 4 DECEMBER 2026", font=BOLD(46), fill=INK)
    d.text((W - MX, 66), "EVERY ONE DATED 4 DEC 2026", font=BOLD(12),
           fill=RED, anchor="ra")
    # red sub-head
    d.text((MX, 106),
           "Wall Street sinks on a jobs shock  ·  Blast kills 5 at Russia's nuclear lab  ·  Papua riots kill 62",
           font=SEMI(14), fill=RED)

    # ---------- stat strip ----------
    sy, sh = 130, 56
    stats = [
        ("62", "PAPUA DEAD", "Reuters / police"),
        ("5", "SAROV DEAD", "Reuters / AP"),
        ("-6,000", "US JOBS, NOV", "US Labor Dept"),
        ("$100bn", "TSMC NEW IN US", "Reuters"),
        ("3,300", "BILLIONAIRES", "UBS"),
        ("21.73", "VIX", "CBOE"),
    ]
    sw = (CW - 5 * 6) / 6
    for i, (num, lab, src) in enumerate(stats):
        x = MX + i * (sw + 6)
        d.rectangle([x, sy, x + sw, sy + sh], fill=CARD, outline=LINE, width=1)
        d.text((x + 8, sy + 3), num, font=BOLD(24), fill=RED)
        d.text((x + 8, sy + 31), lab, font=BOLD(10), fill=INK)
        d.text((x + 8, sy + 44), src, font=REG(8), fill=MUT)

    # ---------- region strip ----------
    d.text((MX, 194), "EAST EUROPE 5   ·   WEST EUROPE 4   ·   USA 7   ·   CANADA 2   ·   LATIN AMERICA 3   ·   MIDDLE EAST 3   ·   AFRICA 3   ·   SE ASIA 2   ·   ASIA-PACIFIC 3   ·   GLOBAL 2   =   34",
           font=BOLD(11), fill=INK)

    # ---------- timeline ----------
    d.text((MX, 212), "THE DAY IN UTC —  07:15  Papua toll 62 (police)    12:50  EU duties on China    13:30  US jobs report    15:01  Kim visit reported    20:05  TSMC $100bn    21:40  NRG breach filing",
           font=MED(10), fill=MUT)

    # ---------- heroes ----------
    hy, hh = 232, 196
    hw = (CW - 2 * 8) / 3

    def hero(x, num, label, headline, deck, source, tag, body):
        d.rectangle([x, hy, x + hw, hy + hh], fill=CARD, outline=LINE, width=1)
        banner(d, x, hy, hw, num, label)
        y = hy + 26
        y = para(d, x + 10, y, headline, BOLD(17), hw - 20, 20, max_lines=2)
        y = para(d, x + 10, y + 2, deck, REG(11), hw - 20, 14, max_lines=2)
        body(x + 10, y + 4, hw - 20)
        d.text((x + 10, hy + hh - 16), source, font=REG(9), fill=MUT)
        tag_chip(d, x + hw - 78, hy + hh - 18, tag)

    def h1_body(x, y, w):
        # horizontal bars: index moves
        rows = [("S&P 500", "-1.47%", 1.47), ("Nasdaq", "-2.37%", 2.37),
                ("Dow", "-0.77%", 0.77)]
        yy = y
        for name, val, mag in rows:
            d.text((x, yy), name, font=MED(10), fill=INK)
            bx = x + 62
            bw = int(mag / 2.5 * (w - 118))
            d.rectangle([bx, yy + 2, bx + bw, yy + 11], fill=RED)
            d.text((bx + bw + 5, yy), val, font=BOLD(10), fill=RED)
            yy += 15
        d.text((x, yy + 2), "WHY IT MATTERS: weak jobs + tech rout = risk-off day;",
               font=SEMI(10), fill=INK)
        d.text((x, yy + 15), "gold $3,807, VIX 21.73.", font=SEMI(10), fill=INK)

    def h2_body(x, y, w):
        d.text((x, y - 6), "5", font=BOLD(46), fill=RED)
        d.text((x + 52, y + 2), "dead · 1 injured", font=BOLD(12), fill=INK)
        d.text((x + 52, y + 19), "radiation 0.08–0.15 μSv/h — normal",
               font=REG(10), fill=MUT)
        yy = y + 46
        d.text((x, yy), "WHY IT MATTERS: a blast at the heart of Russia's",
               font=SEMI(10), fill=INK)
        d.text((x, yy + 13), "weapons labs, hours after drone strikes nearby.",
               font=SEMI(10), fill=INK)

    def h3_body(x, y, w):
        rows = [("Wamena", 39, "39"), ("Rest of Papua", 23, "23")]
        yy = y
        for name, mag, val in rows:
            d.text((x, yy), name, font=MED(10), fill=INK)
            bx = x + 96
            bw = int(mag / 39.0 * (w - 130))
            d.rectangle([bx, yy + 2, bx + bw, yy + 11], fill=RED)
            d.text((bx + bw + 5, yy), val, font=BOLD(10), fill=RED)
            yy += 15
        d.text((x, yy + 2), "WHY IT MATTERS: deadliest unrest in years; fake",
               font=SEMI(10), fill=INK)
        d.text((x, yy + 15), "news of 18 student deaths sparked the riots.",
               font=SEMI(10), fill=INK)

    hero(MX, 1, "USA · MARKETS", "US jobs shock sinks Wall Street",
         "Economy shed 6,000 jobs in Nov; jobless 4.0%. S&P 7,297, Nasdaq 24,187, Dow 50,761.",
         "US Labor Dept / Bloomberg", "OFFICIAL", h1_body)
    hero(MX + hw + 8, 2, "RUSSIA · BLAST", "Blast kills 5 at Russia's nuclear arms lab",
         "Powder charge detonates at Sarov centre; reported 4 Dec. Officials: no radiation leak.",
         "Reuters / AP", "CONFIRMED", h2_body)
    hero(MX + 2 * (hw + 8), 3, "INDONESIA · PAPUA", "Papua riots kill 62, toll rises",
         "Police: 62 dead, 69 injured, 11,000 evacuated after hoax-fuelled unrest.",
         "Reuters / police", "OFFICIAL", h3_body)

    # ---------- medium cards 4-13 ----------
    my, mh = 436, 100
    mw = (CW - 4 * 8) / 5
    mediums = [
        (4, "USA · CHIPS", "TSMC adds $100bn to US chip bet",
         "New $100bn on top of $265bn planned; total $365bn. Trump at Phoenix groundbreaking.",
         "Reuters", "OFFICIAL"),
        (5, "USA · TECH", "Nvidia chief grilled by Senate",
         "Senators from both parties reject his testimony on affair and chip smuggling.",
         "Reuters", "CONFIRMED"),
        (6, "UKRAINE · WAR", "Kyiv hit in daylight for third day",
         "Strikes damage German embassy and National Opera; Ukraine hits Sverdlov plant.",
         "Kyiv Independent", "REPORTED"),
        (7, "UK / FRANCE", "Kremlin fake transcript denounced",
         "Moscow reads out bogus Burnham-Macron call; London and Paris call it fake.",
         "AP", "CONFIRMED"),
        (8, "NATO", "Rubio: Russia not serious on peace",
         "Secretary of State tells NATO envoys Moscow is not serious about a peace deal.",
         "Wall Street Journal", "REPORTED"),
        (9, "EU · DEFENCE", "EU frees €1.79bn for Kyiv defence",
         "More cash for Kyiv air defence as Europe vows a tougher shadow-fleet clampdown.",
         "EU / Reuters", "OFFICIAL"),
        (10, "NORWAY · NOBEL", "Nobel chief ousted, Trump cheers",
         "Labour's decision came Wed 2 Dec; Trump cheered it Thu 4 Dec. First ouster in 125 years.",
         "AP / AFP", "CONFIRMED"),
        (11, "GLOBAL · WEALTH", "Billionaires pass 3,300",
         "UBS: wealth jumps a quarter to a record $19.7tn; population up 13% to 3,300+.",
         "UBS", "OFFICIAL"),
        (12, "VENEZUELA", "Gonzalez returns to Venezuela",
         "Back after 27 months in Spanish exile; renews claim to the 2024 election win.",
         "AP / AFP", "CONFIRMED"),
        (13, "LEBANON", "Hezbollah 'day of rage' in Lebanon",
         "Fourth day of protests over explosives case; roads blocked, 17 detained in Beirut.",
         "AP / Reuters", "CONFIRMED"),
    ]
    for i, (num, label, head, deck, src, tag) in enumerate(mediums):
        col, row = i % 5, i // 5
        x = MX + col * (mw + 8)
        y = my + row * (mh + 8)
        d.rectangle([x, y, x + mw, y + mh], fill=CARD, outline=LINE, width=1)
        d.rectangle([x, y, x + mw, y + 18], fill=RED)
        d.text((x + 6, y + 2), str(num), font=BOLD(12), fill=(255, 255, 255))
        d.text((x + 24, y + 3), label, font=BOLD(9), fill=(255, 255, 255))
        yy = y + 22
        yy = para(d, x + 7, yy, head, BOLD(12), mw - 14, 14, max_lines=2)
        para(d, x + 7, yy + 1, deck, REG(9.5), mw - 14, 12, max_lines=2)
        d.text((x + 7, y + mh - 13), src, font=REG(8), fill=MUT)
        tag_chip(d, x + mw - 72, y + mh - 15, tag)

    # ---------- ALSO list 14-34 ----------
    ay = 652
    d.rectangle([MX, ay, W - MX, ay + 22], fill=INK)
    d.text((MX + 8, ay + 3), "ALSO ON 4 DECEMBER  —  21 MORE STORIES", font=BOLD(13),
           fill=(255, 255, 255))
    briefs = [
        (14, "EU: Meta failed on scam ads", "European Commission", "OFFICIAL"),
        (15, "EU duties on China tyres, paper", "European Commission", "OFFICIAL"),
        (16, "Canada to miss climate targets", "Reuters", "OFFICIAL"),
        (17, "Vatican panel faults Church on abuse", "Reuters", "OFFICIAL"),
        (18, "Strongest El Nino on record persists", "UN / WMO", "OFFICIAL"),
        (19, "France returns 'human zoo' remains", "AP", "CONFIRMED"),
        (20, "Philippines VP testifies at trial", "AP", "CONFIRMED"),
        (21, "Congo rebels rage on, a year on", "AP", "REPORTED"),
        (22, "Haiti forces breach gang stronghold", "SCMP / AFP", "REPORTED"),
        (23, "South Africa crush Bangladesh by 123", "Sportradar", "OFFICIAL"),
        (24, "Scorchers win WBBL Challenger", "WBBL", "OFFICIAL"),
        (25, "Bavuma back for England Tests", "Reuters", "OFFICIAL"),
        (26, "Houthis strike Saudi base, 4 killed", "AP", "REPORTED"),
        (27, "Iran courts neighbours at summit", "AP", "REPORTED"),
        (28, "US jobless claims hit 57-year low", "US Labor Dept", "OFFICIAL"),
        (29, "NRG Energy discloses data breach", "Reuters / SEC", "OFFICIAL"),
        (30, "Judge blocks Trump arch project", "Business Standard", "OFFICIAL"),
        (31, "Ex-Trump adviser pleads guilty", "Business Standard", "REPORTED"),
        (32, "Kim's China visit reported", "Reuters", "REPORTED"),
        (33, "India baby-goods IPO falls short", "Reuters", "OFFICIAL"),
        (34, "Canada factory gauge cools", "Reuters", "OFFICIAL"),
    ]
    bf = MED(10.5)
    colw = (CW - 16) / 2
    for i, (num, head, src, tag) in enumerate(briefs):
        col = 0 if i < 11 else 1
        row = i if i < 11 else i - 11
        x = MX + col * (colw + 16)
        y = ay + 28 + row * 15
        line = f"{num}. {head} — {src} [{tag}]"
        d.text((x, y), line, font=bf, fill=INK)
    by_end = ay + 28 + 11 * 15  # 845

    # ---------- bottom row: map / date check / how sure ----------
    by = by_end + 6
    bh = 1010 - by
    mapx, mapw = MX, 400
    dcx, dcw = MX + 408, 300
    hsx, hsw = MX + 716, CW - 716

    # map
    d.rectangle([mapx, by, mapx + mapw, by + bh], fill=CARD, outline=LINE, width=1)
    d.text((mapx + 8, by + 5), "WHERE IT HAPPENED", font=BOLD(12), fill=INK)
    mx0, my0, mw2, mh2 = mapx + 6, by + 24, mapw - 12, bh - 30
    d.rectangle([mx0, my0, mx0 + mw2, my0 + mh2], fill=SEA)
    def ll(lon, lat):
        return (mx0 + (lon + 180) / 360 * mw2,
                my0 + (90 - lat) / 180 * mh2)
    continents = [
        [(-168,66),(-140,70),(-125,72),(-110,73),(-95,80),(-85,76),(-75,73),(-60,60),(-55,47),(-65,45),(-75,40),(-80,32),(-85,30),(-90,21),(-97,16),(-105,20),(-115,28),(-125,40),(-140,60),(-165,60)],
        [(-80,10),(-72,12),(-60,8),(-50,0),(-40,-5),(-35,-8),(-40,-20),(-48,-28),(-58,-35),(-65,-40),(-70,-50),(-73,-40),(-72,-20),(-70,-18),(-80,-5)],
        [(-10,36),(-9,43),(-2,48),(0,50),(3,53),(8,57),(10,59),(18,56),(21,55),(24,59),(28,60),(30,62),(25,65),(20,70),(15,68),(10,64),(5,60),(5,58),(0,55),(-5,50),(-10,48),(-10,40)],
        [(-17,15),(-10,30),(0,35),(10,37),(20,32),(32,31),(35,28),(40,15),(43,11),(48,11),(51,10),(44,0),(40,-10),(35,-20),(32,-28),(26,-34),(19,-35),(15,-27),(12,-18),(13,-10),(9,4),(-8,5),(-15,11)],
        [(30,62),(40,68),(55,68),(70,72),(90,75),(110,76),(130,72),(150,70),(160,66),(162,60),(158,52),(142,50),(140,40),(135,35),(130,33),(127,35),(122,38),(120,30),(110,20),(105,10),(100,8),(98,15),(95,20),(90,22),(85,20),(80,15),(77,8),(75,20),(70,25),(60,25),(55,26),(50,29),(48,30),(43,28),(40,20),(35,15),(35,12),(43,12),(50,15),(55,20),(58,25)],
        [(113,-22),(114,-30),(115,-35),(124,-33),(130,-32),(135,-35),(140,-38),(145,-38),(150,-37),(153,-32),(150,-25),(146,-19),(142,-11),(137,-12),(132,-12),(130,-13),(126,-14),(122,-17),(118,-20)],
    ]
    for poly in continents:
        d.polygon([ll(lon, lat) for lon, lat in poly], fill=LAND,
                  outline=(120, 130, 118))
    pins = [
        (1, 43.3, 54.9, 14, 8), (2, -74, 40.7, 0, 0), (3, 138.9, -4.1, 0, 0),
        (4, -112, 33.4, 0, 0), (5, -77, 38.9, -16, -12),
        (6, 30.5, 50.4, -2, -16), (7, 2.3, 48.8, -28, -12),
        (8, 4.35, 50.85, -8, 14), (9, 4.35, 50.85, 16, 12),
        (10, 10.75, 59.9, -18, -18), (11, 6.1, 46.2, 34, 2),
        (12, -66.9, 10.5, 0, 0), (13, 35.5, 33.9, -30, 18),
    ]
    for num, lon, lat, dx, dy in pins:
        px, py = ll(lon, lat)
        cx, cy = px + dx, py + dy
        if dx or dy:
            d.line([px, py, cx, cy], fill=INK, width=1)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((cx, cy - 5), str(num), font=BOLD(9), fill=(255, 255, 255),
               anchor="ma")

    # date check
    d.rectangle([dcx, by, dcx + dcw, by + bh], fill=(255, 243, 224),
                outline=LINE, width=1)
    d.text((dcx + 8, by + 5), "DATE CHECK", font=BOLD(12), fill=RED)
    d.text((dcx + 8, by + 22), "Left out — not 4 Dec news:", font=SEMI(10), fill=INK)
    dc_lines = [
        "• US stocks Thu 3 Dec close (S&P +0.06%) — not today's close",
        "• China humanoid military robot unveiled — Thu 3 Dec",
        "• Nobel chair decision — Wed 2 Dec (Trump's reaction is 4 Dec)",
    ]
    yy = by + 38
    for ln in dc_lines:
        yy = para(d, dcx + 8, yy, ln, REG(10), dcw - 16, 13, max_lines=2)
        yy += 2
    d.text((dcx + 8, yy + 4), "Not yet:", font=SEMI(10), fill=INK)
    yy = para(d, dcx + 8, yy + 18,
              "• Nobel Peace Prize ceremony — 10 Dec\n• S. Africa v England Tests start — 17 Dec",
              REG(10), dcw - 16, 13)

    # how sure
    d.rectangle([hsx, by, hsx + hsw, by + bh], fill=CARD, outline=LINE, width=1)
    d.text((hsx + 8, by + 5), "HOW SURE", font=BOLD(12), fill=INK)
    hs_lines = [
        ("OFFICIAL", "official source"),
        ("CONFIRMED", "2+ outlets"),
        ("REPORTED", "1 outlet"),
        ("CLAIM", "one side only"),
    ]
    yy = by + 24
    for tag, desc in hs_lines:
        d.text((hsx + 8, yy), tag, font=BOLD(10), fill=RED)
        d.text((hsx + 92, yy), desc, font=REG(10), fill=INK)
        yy += 16
    d.line([hsx + 8, yy + 2, hsx + hsw - 8, yy + 2], fill=LINE, width=1)
    yy = para(d, hsx + 8, yy + 8,
              "Every story here happened, or was first reported, on 4 December 2026.",
              SEMI(10), hsw - 16, 13, max_lines=3)
    d.text((hsx + 8, yy + 4), "Sources named beside each story.", font=REG(9), fill=MUT)
    d.text((hsx + 8, yy + 16), "Original drawings.", font=REG(9), fill=MUT)

    img.save(OUT, optimize=True)
    return OUT

if __name__ == "__main__":
    print(render())
