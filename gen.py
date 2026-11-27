# gen.py — NEWS-26 b127, layout V123 (triple hero bands, art kiri/kanan bergantian)
# Renders entry.png (1024x1024) from the verified 26 Nov 2026 canon.
# All text is measured with PIL; asserts fail the build on any overflow,
# truncation, dot/label collision, timeline overlap or forbidden string.
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

PAPER = (247, 243, 232)
INK = (26, 26, 26)
NAVY = (20, 38, 63)
NAVY2 = (31, 58, 95)
RED = (179, 38, 30)
GOLD = (245, 215, 110)
GOLD_D = (146, 108, 10)
GREEN = (27, 94, 60)
CARD_BG = (255, 255, 255)
LINE = (180, 172, 150)
MUTED = (90, 88, 80)
SEA = (191, 211, 230)
LAND = (216, 205, 178)
LAND_EDGE = (150, 138, 105)

# ---------------- content (verified canon, 26 Nov 2026) ----------------
HEROES = [
    dict(tag="HERO 1", place="NEW YORK", cls="[C]", color=NAVY2,
         head="MACY'S 100TH PARADE POSTPONED",
         deck="First weather postponement in the parade's 100-year history \u2014 a Thanksgiving storm grounded the giant balloons.",
         why="WHY IT MATTERS: America's most iconic Thanksgiving parade moves to Saturday, the first weather delay in a century, after gusts hit 60 mph.",
         stat="100TH EDITION \u00b7 GUSTS 60 MPH \u00b7 BACK SAT 28 NOV, 08:30 ET",
         art="balloon"),
    dict(tag="HERO 2", place="STRAIT OF HORMUZ", cls="[CL]", color=RED,
         head="IRGC CLAIMS 2 TANKERS HIT BY MINES",
         deck="Tehran says a supertanker carrying 2 million barrels was among two tankers mined near Khasab; the claim is unverified.",
         why="WHY IT MATTERS: The claim widens the Iran war to the world's key oil chokepoint, and Brent crude rose to $93.8 a barrel.",
         stat="2M BARRELS \u00b7 BRENT $93.8 (+0.9%) \u00b7 IRAN WAR DAY 272",
         art="tanker"),
    dict(tag="HERO 3", place="GLOBAL MARKETS", cls="[C]", color=GREEN,
         head="TARIFFS MILDER THAN FEARED \u2014 STOCKS REBOUND",
         deck="Stocks in Europe and Asia rose as Trump's new duties will not stack on July tariffs; 14 partners face levies, China 20%.",
         why="WHY IT MATTERS: Investors judged the salvo less harsh than feared, lifting shares while Wall Street stayed shut for Thanksgiving.",
         stat="14 PARTNERS \u00b7 STOXX +1.6% \u00b7 MSCI +0.4%",
         art="chart"),
]

CARDS = [
    ("01", "GAZA", "[C]", "9 KILLED IN GAZA OVERNIGHT",
     "Israeli strike kills Hamas education official Abu Nada and wife.",
     "9 KILLED \u00b7 3RD NIGHT OF STRIKES"),
    ("02", "KYIV", "[C]", "BALLISTIC STRIKE HITS KYIV MALL",
     "Russian missiles and 113 drones hit overnight; 7 hurt in Desnianskyi.",
     "7 HURT \u00b7 113 DRONES"),
    ("03", "BOGOR", "[C]", "BOGOR MINE FLOOD KILLS 13",
     "Illegal gold mine floods ~100 m down after rain; 13 dead, 13 missing.",
     "13 DEAD \u00b7 13 MISSING"),
    ("04", "JERUSALEM", "[R]", "JUDGE URGES BRIBERY CHARGE DROPPED",
     "Judge urges prosecutors to drop Case 4000, the only bribery count.",
     "CASE 4000 \u00b7 ONLY BRIBERY COUNT"),
    ("05", "PYONGYANG", "[R]", "KIM TOURS NUCLEAR PLANT",
     "Kim visits a nuclear-material factory, urges wider tactical nukes.",
     "TACTICAL NUKES PUSH"),
    ("06", "WASHINGTON", "[C]", "SPACEX CLEARED FOR 1M SATELLITES",
     "FCC approves Starmind orbital data centres on 25 Nov; reported 26 Nov.",
     "1M ORBITAL MODULES"),
    ("07", "LONDON", "[C]", "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic, year to June 2026.",
     "77,000 \u00b7 LOWEST SINCE 1997"),
    ("08", "MOSCOW", "[C]", "RUSSIA PASSES RECORD MILITARY BUDGET",
     "Lawmakers approve the biggest post-Soviet military budget.",
     "RECORD POST-SOVIET BUDGET"),
    ("09", "BANGKOK", "[C]", "BANGKOK OIL DEPOT BLAST HURTS 7",
     "Blast at a Bangkok oil depot injures 7; fire out in ~30 minutes.",
     "7 HURT \u00b7 FIRE OUT ~30 MIN"),
    ("10", "COLOGNE", "[C]", "2 HELD OVER SYNAGOGUE PLOT",
     "Iraqi suspects held in Cologne and Heidelberg over March plot.",
     "2 HELD \u00b7 COLOGNE + HEIDELBERG"),
]

ALSO = [
    "Kushner calls Putin 'grandmaster of politics' [R]",
    "Belarus offers Zelensky a Moscow flight; he declines [R]",
    "Eisenkot seals first Israeli coalition deal [C]",
    "Merz warns Russia's aims go beyond Ukraine [C]",
    "UK on alert over drone threat to air bases [R]",
    "Norse Atlantic halts all flights, warns of collapse [C]",
    "Poundland enters administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m over harmful posts [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Estonia decides to close its border [C]",
    "Copernicus: longest stretch above 2\u00b0C warming [C]",
    "Nvidia halts AI server shipments to four nations [R]",
    "US Bitcoin funds hit record $4.94bn [C]",
    "Ukraine drones damage 5 jets at Savasleyka base [R]",
    "Subkhankulovo pump station burns in Bashkortostan [R]",
    "Kryvyi Rih strike wounds 18 [C]",
    "Couple, 37 and 38, killed in Kharkiv flat [C]",
    "Cargo ship near Odesa reportedly hit [R]",
    "UN rights chief warns of Gaza atrocity crimes [C]",
    "Russia claims Kyiv strike hit drone sites [R]",
    "ECB picks de Cos for top banking role [C]",
    "Bears beat Lions 39\u201335 on Thanksgiving [C]",
    "Eagles edge Cowboys 39\u201338 on Thanksgiving [C]",
    "Bills beat Chiefs 13\u201310 [C]",
    "Congo Ebola: 12,021 cases, 5,904 dead [C]",
    "Musk pledges 2 SpaceX shares per child [R]",
    "Duran Duran's Andy Taylor dies at 65, 25 Nov [CL]",
    "Steelers release Aaron Rodgers, 25 Nov [CL]",
    "NBC to air the 2025 parade rerun on Thursday [C]",
    "Philadelphia parade, oldest in US, also cancelled [C]",
    "NYC Mayor Mamdani to miss Saturday parade [C]",
    "UKMTO: blast 50 nm west of Dubai, crew safe [C]",
    "UKMTO: tanker hit 18 nm east of Khasab, 25 Nov [CL]",
    "Houthi claim strike on Ras Tanura refinery, 25 Nov [CL]",
    "Gold $3,572 an ounce, down 0.2% on Thursday [C]",
    "Nvidia $2.3tn below its October peak [C]",
    "Wall Street shut for Thanksgiving; futures +0.5% [C]",
]

DATE_CHECK = [
    "DATE CHECK \u2014 NOT 26 NOV, LEFT OUT ON PURPOSE: COP31 climate talks failed (22 Nov) \u00b7 Shenzhou-24 launch (25 Nov) \u00b7 Cairo tanker blast, 31 dead (25 Nov) \u00b7 Cartagena hostages freed (25 Nov)",
    "Australia\u2013Solomon Islands pact (25 Nov) \u00b7 UK energy prices +26% (25 Nov) \u00b7 Huawei convicted (24 Nov)",
]

TIMELINE = [
    "00:30 KYIV MALL HIT",
    "06:00 GAZA: 9 KILLED",
    "10:00 NYC WIND ALERT",
    "12:00 HORMUZ CLAIM",
    "14:00 STOXX REBOUNDS",
    "18:00 MIGRATION 77,000",
]

# map pins: (label, lon, lat, nudge_x_px, nudge_y_px)
PINS = [
    ("NEW YORK", -74.0, 40.7, 0, 0),
    ("LONDON", -0.1, 51.5, 0, 0),
    ("COLOGNE", 7.0, 50.9, 6, 0),
    ("KYIV", 30.5, 50.4, 0, 0),
    ("MOSCOW", 37.6, 55.7, 4, -4),
    ("GAZA", 34.5, 31.5, 0, 0),
    ("HORMUZ", 56.3, 26.6, 0, 0),
    ("BANGKOK", 100.5, 13.7, 0, 0),
    ("BOGOR", 106.8, -6.6, 0, 0),
    ("PYONGYANG", 125.7, 39.0, 0, 0),
]

# ---------------- world map polygons (lon, lat) ----------------
NA = [(-168,65),(-160,58),(-152,60),(-140,60),(-135,57),(-130,54),(-125,49),(-124,42),(-120,34),(-114,29),(-110,24),(-105,20),(-97,16),(-92,15),(-86,13),(-83,9),(-79,9),(-77,8),(-80,10),(-83,15),(-87,21),(-90,21),(-91,19),(-97,26),(-93,30),(-89,30),(-84,30),(-81,26),(-80,32),(-76,35),(-74,40),(-70,42),(-68,45),(-65,44),(-60,47),(-55,52),(-60,55),(-65,60),(-68,58),(-78,62),(-85,66),(-92,66),(-95,69),(-110,68),(-125,70),(-140,70),(-155,71),(-165,68)]
SA = [(-79,9),(-77,4),(-80,-3),(-81,-6),(-77,-12),(-72,-18),(-70,-23),(-70,-30),(-72,-37),(-73,-44),(-74,-50),(-70,-54),(-66,-55),(-65,-45),(-62,-41),(-58,-35),(-52,-33),(-48,-28),(-41,-23),(-39,-17),(-35,-9),(-35,-6),(-40,-3),(-44,-2),(-50,0),(-53,4),(-58,6),(-62,9),(-68,11),(-72,12),(-76,10)]
EURASIA = [(-10,36),(-9,43),(-2,48),(-1,50),(3,51),(5,53),(8,55),(8,57),(11,58),(18,56),(21,55),(24,58),(28,60),(30,62),(35,65),(40,67),(45,68),(52,68),(58,69),(66,70),(72,72),(78,72),(85,74),(95,76),(105,77),(113,73),(120,73),(128,71),(135,71),(142,72),(150,70),(158,69),(162,65),(170,66),(178,65),(178,62),(170,60),(162,60),(158,52),(156,50),(150,45),(142,40),(137,38),(132,43),(130,40),(128,38),(126,35),(124,37),(122,39),(120,34),(118,30),(114,28),(110,21),(108,18),(106,10),(104,9),(101,7),(99,9),(97,12),(94,16),(92,21),(89,22),(86,20),(82,17),(80,13),(77,8),(75,10),(73,16),(71,21),(68,22),(66,25),(62,25),(58,25),(57,26),(56,27),(54,26),(52,26),(50,29),(48,30),(44,31),(40,34),(36,36),(33,36),(30,36),(27,37),(23,36),(22,38),(19,40),(16,38),(15,40),(12,44),(8,44),(3,43),(0,39),(-2,37),(-6,36)]
ARABIA = [(34,29),(35,27),(36,24),(38,20),(39,17),(41,14),(43,12),(45,13),(48,14),(52,15),(55,17),(58,20),(59,23),(58,25),(57,26),(56,27),(54,26),(52,27),(50,29),(48,30),(46,30),(44,31),(42,32),(40,34),(38,36),(36,36),(35,34),(34,32),(33,30)]
UK = [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(1,51),(-2,50)]
AFRICA = [(-6,35),(-10,31),(-15,27),(-17,21),(-17,15),(-15,12),(-13,8),(-8,5),(-4,5),(2,6),(6,4),(9,4),(9,-1),(12,-5),(13,-10),(12,-17),(14,-22),(16,-28),(18,-32),(20,-35),(26,-34),(28,-30),(32,-26),(35,-22),(36,-18),(40,-15),(40,-10),(42,-5),(44,-2),(46,0),(48,2),(51,10),(51,12),(48,11),(44,11),(43,12),(40,15),(39,18),(37,20),(35,23),(34,27),(32,31),(30,32),(25,32),(20,32),(15,32),(11,34),(10,37),(6,37),(0,36)]
AUSTRALIA = [(114,-22),(113,-26),(115,-32),(118,-35),(124,-33),(130,-32),(135,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-23),(146,-19),(142,-11),(142,-15),(136,-15),(135,-12),(132,-11),(130,-13),(126,-14),(122,-17),(118,-20)]
SUMATRA = [(95,5),(98,3),(101,0),(104,-3),(106,-6),(103,-5),(99,-1),(95,3)]
JAVA = [(105,-6),(114,-6),(114,-9),(105,-9)]
BORNEO = [(109,1),(111,2),(114,4),(117,6),(119,1),(117,-2),(114,-3),(110,-2)]
NEWGUINEA = [(131,-1),(136,-2),(141,-3),(146,-6),(150,-9),(147,-9),(142,-8),(137,-6),(132,-3)]
LAND_POLYS = [NA, SA, EURASIA, ARABIA, UK, AFRICA, AUSTRALIA, SUMATRA, JAVA, BORNEO, NEWGUINEA]

def point_in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

def on_land(lon, lat):
    return any(point_in_poly(lon, lat, p) for p in LAND_POLYS)

# ---------------- text helpers ----------------
def text_w(font, s):
    return font.getbbox(s)[2]

def wrap(font, s, max_w, max_lines=None):
    """Greedy wrap; FAILS if any word alone exceeds max_w or lines exceed max_lines."""
    words = s.split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if text_w(font, trial) <= max_w:
            cur = trial
        else:
            assert cur, "WORD TOO LONG: %r" % wd
            lines.append(cur)
            cur = wd
            assert text_w(font, cur) <= max_w, "WORD TOO LONG: %r" % wd
    if cur:
        lines.append(cur)
    if max_lines is not None:
        assert len(lines) <= max_lines, "WRAP %d LINES > %d: %r" % (len(lines), max_lines, s)
    return lines

def draw_lines(d, lines, x, y, font, fill, lh):
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + len(lines) * lh

def _art_char_boxes(font, s, x, y):
    """Per-character ink boxes for text drawn at (x, y) with PIL's default
    top-left anchor; advance uses getlength so boxes track real glyph places."""
    boxes, cx = [], x
    for ch in s:
        b = font.getbbox(ch)
        boxes.append((cx + b[0], y + b[1], cx + b[2], y + b[3]))
        cx += font.getlength(ch)
    return boxes

def _rects_overlap(a, b):
    return not (a[2] <= b[0] or a[0] >= b[2] or a[3] <= b[1] or a[1] >= b[3])

def check_art_labels(art_name, bw, bh, labels, shapes):
    """Assert (a) every label drawn on art sits whole inside its art box and
    (b) no art shape's bounding box touches any label character's ink box."""
    for text, x, y, font in labels:
        boxes = _art_char_boxes(font, text, x, y)
        lx0 = min(b[0] for b in boxes)
        ly0 = min(b[1] for b in boxes)
        lx1 = max(b[2] for b in boxes)
        ly1 = max(b[3] for b in boxes)
        assert 0 <= lx0 and 0 <= ly0 and lx1 <= bw and ly1 <= bh, \
            "%s label %r escapes art box: ink (%d,%d)-(%d,%d) vs %dx%d" % (
                art_name, text, lx0, ly0, lx1, ly1, bw, bh)
        for b in boxes:
            for sname, sb in shapes:
                assert not _rects_overlap(b, sb), \
                    "%s label %r char box %s hits shape %s %s" % (
                        art_name, text, b, sname, sb)

# ---------------- hero scenes (each drawn on its own layer, clamped) ----------------
def scene_balloon(bw, bh):
    im = Image.new("RGB", (bw, bh), (135, 178, 214))
    d = ImageDraw.Draw(im)
    shapes = []
    labels = []
    d.rectangle([0, bh - 34, bw, bh], fill=(70, 76, 84))
    d.rectangle([0, bh - 34, bw, bh - 30], fill=(200, 200, 200))
    shapes.append(("street", (0, bh - 34, bw, bh)))
    for bx, by, s in [(60, 26, 0.9), (150, 8, 1.0), (240, 30, 0.8)]:
        d.ellipse([bx, by, bx + 34 * s, by + 12 * s], fill=(240, 244, 248))
        shapes.append(("cloud", (bx, by, bx + 34 * s, by + 12 * s)))
    # buildings
    for bx, bhgt, bw2 in [(0, 46, 34), (40, 62, 30), (76, 40, 36), (200, 58, 32), (238, 44, 34), (276, 66, 26)]:
        d.rectangle([bx, bh - 34 - bhgt, bx + bw2, bh - 34], fill=(88, 96, 110))
        shapes.append(("building", (bx, bh - 34 - bhgt, bx + bw2, bh - 34)))
    # big balloon (red) + small balloon (blue), fully inside the layer
    d.ellipse([118, 18, 198, 96], fill=(179, 38, 30))
    shapes.append(("balloon-red", (118, 18, 198, 96)))
    d.polygon([(158, 96), (150, 122), (166, 122)], fill=(140, 30, 24))
    shapes.append(("basket-red", (150, 96, 166, 122)))
    d.line([(158, 122), (158, 138)], fill=(60, 60, 60), width=2)
    shapes.append(("string-red", (157, 122, 159, 138)))
    d.ellipse([36, 44, 92, 102], fill=(31, 58, 95))
    shapes.append(("balloon-blue", (36, 44, 92, 102)))
    d.polygon([(64, 102), (58, 122), (70, 122)], fill=(22, 44, 74))
    shapes.append(("basket-blue", (58, 102, 70, 122)))
    d.line([(64, 122), (64, 138)], fill=(60, 60, 60), width=2)
    shapes.append(("string-blue", (63, 122, 65, 138)))
    d.ellipse([222, 58, 272, 108], fill=(201, 162, 39))
    shapes.append(("balloon-gold", (222, 58, 272, 108)))
    d.polygon([(247, 108), (241, 124), (253, 124)], fill=(160, 128, 30))
    shapes.append(("basket-gold", (241, 108, 253, 124)))
    # FIX (b127 rev): label was drawn at x=bw-58, but "100TH" is 72 px wide,
    # so it ran 14 px past the art edge and lost its "H". Anchored to the
    # measured text width now, 10 px inside the right edge.
    f_lab = F("DejaVuSans-Bold.ttf", 20)
    lab = "100TH"
    lx = bw - text_w(f_lab, lab) - 10
    ly = 4
    d.text((lx, ly), lab, font=f_lab, fill=(255, 255, 255))
    labels.append((lab, lx, ly, f_lab))
    check_art_labels("balloon", bw, bh, labels, shapes)
    return im

def scene_tanker(bw, bh):
    im = Image.new("RGB", (bw, bh), (24, 42, 58))
    d = ImageDraw.Draw(im)
    shapes = []
    labels = []
    d.rectangle([0, bh - 52, bw, bh], fill=(16, 54, 74))
    shapes.append(("sea", (0, bh - 52, bw, bh)))
    for i in range(0, bw, 26):
        d.arc([i, bh - 46, i + 22, bh - 30], 0, 180, fill=(90, 140, 170), width=2)
        shapes.append(("wave", (i, bh - 46, i + 22, bh - 30)))
    # tanker hull + superstructure, inside the layer
    d.rectangle([18, bh - 96, 282, bh - 52], fill=(40, 40, 44))
    shapes.append(("hull", (18, bh - 96, 282, bh - 52)))
    d.rectangle([18, bh - 96, 282, bh - 88], fill=(150, 40, 32))
    shapes.append(("hull-stripe", (18, bh - 96, 282, bh - 88)))
    d.rectangle([196, bh - 128, 262, bh - 96], fill=(210, 210, 210))
    shapes.append(("superstructure", (196, bh - 128, 262, bh - 96)))
    d.rectangle([206, bh - 138, 252, bh - 128], fill=(180, 180, 180))
    shapes.append(("bridge", (206, bh - 138, 252, bh - 128)))
    # FIX (b127 rev): blast circles were centred at y=bh-118..bh-114, so the
    # r=16 blast (top y=12) covered the "STRAIT OF HORMUZ" label (ink
    # y=10..19) and hid the "F" in "OF". Blasts now sit on the deck edge
    # (centres y=bh-98), tops >= y=32, 13 px clear of the label.
    for fx, fy, r in [(60, bh - 98, 16), (86, bh - 98, 12), (110, bh - 98, 10)]:
        d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=(255, 170, 40))
        d.ellipse([fx - r // 2, fy - r // 2, fx + r // 2, fy + r // 2], fill=(255, 220, 120))
        shapes.append(("blast", (fx - r, fy - r, fx + r, fy + r)))
    # mines (spiked circles) in the water, clear of the hull
    for mx, my in [(20, bh - 26), (286, bh - 20)]:
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(30, 30, 30), outline=(200, 200, 200))
        for ang in range(0, 360, 45):
            import math
            x2 = mx + 11 * math.cos(math.radians(ang))
            y2 = my + 11 * math.sin(math.radians(ang))
            d.line([(mx, my), (x2, y2)], fill=(200, 200, 200), width=1)
        shapes.append(("mine", (mx - 11, my - 11, mx + 11, my + 11)))
    f_lab = F("DejaVuSans-Bold.ttf", 13)
    lab = "STRAIT OF HORMUZ"
    d.text((8, 6), lab, font=f_lab, fill=(255, 220, 120))
    labels.append((lab, 8, 6, f_lab))
    check_art_labels("tanker", bw, bh, labels, shapes)
    return im

def scene_chart(bw, bh):
    im = Image.new("RGB", (bw, bh), (232, 240, 232))
    d = ImageDraw.Draw(im)
    shapes = []
    labels = []
    # grid lines start at y=26 (was 20): the y=20 line grazed the bottom of
    # the "+1.6%" label ink (y=8..21), which the new label check would flag.
    for gy in range(26, bh - 20, 22):
        d.line([(14, gy), (bw - 14, gy)], fill=(200, 214, 200), width=1)
        shapes.append(("grid", (14, gy, bw - 14, gy + 1)))
    bars = [(30, 88), (70, 76), (110, 82), (150, 60), (190, 44), (230, 30), (268, 18)]
    for bx, top in bars:
        d.rectangle([bx, top, bx + 24, bh - 30], fill=(46, 125, 80))
        shapes.append(("bar", (bx, top, bx + 24, bh - 30)))
    pts = [(42, 84), (82, 72), (122, 78), (162, 56), (202, 40), (242, 26), (280, 14)]
    d.line(pts, fill=(179, 38, 30), width=3)
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        shapes.append(("trend", (min(x1, x2) - 2, min(y1, y2) - 2, max(x1, x2) + 2, max(y1, y2) + 2)))
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(179, 38, 30))
        shapes.append(("trend-dot", (px - 4, py - 4, px + 4, py + 4)))
    f_lab = F("DejaVuSans-Bold.ttf", 18)
    lab = "+1.6%"
    d.text((10, 4), lab, font=f_lab, fill=(27, 94, 60))
    labels.append((lab, 10, 4, f_lab))
    check_art_labels("chart", bw, bh, labels, shapes)
    return im

SCENES = {"balloon": scene_balloon, "tanker": scene_tanker, "chart": scene_chart}

# ---------------- layout ----------------
MX = 12
RX = 1012
IMG = Image.new("RGB", (W, H), PAPER)
D = ImageDraw.Draw(IMG)

def panel(x, y, w, h, fill=CARD_BG, outline=LINE, width=1):
    D.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=width)

# masthead
D.rectangle([0, 0, W, 56], fill=NAVY)
f_title = F("DejaVuSans-Bold.ttf", 30)
f_mdate = F("DejaVuSans-Bold.ttf", 15)
f_msub = F("DejaVuSans.ttf", 11)
D.text((14, 11), "THE WORLD IN ONE DAY", font=f_title, fill=(247, 243, 232))
md = "THURSDAY 26 NOVEMBER 2026"
ms = "50 STORIES \u00b7 10 REGIONS \u00b7 ONE DAY"
D.text((RX - text_w(f_mdate, md), 9), md, font=f_mdate, fill=(247, 243, 232))
D.text((RX - text_w(f_msub, ms), 30), ms, font=f_msub, fill=(200, 210, 225))
assert text_w(f_title, "THE WORLD IN ONE DAY") + 14 < RX - text_w(f_mdate, md) - 20, "masthead overlap"

# DATE CHECK band (2 lines, all 7 exclusions)
D.rectangle([MX, 60, RX, 98], fill=GOLD, outline=GOLD_D, width=1)
f_dc = F("DejaVuSans.ttf", 10)
dc1 = "DATE CHECK \u2014 NOT 26 NOV, LEFT OUT: COP31 talks failed (22 Nov) \u00b7 Shenzhou-24 launch (25 Nov) \u00b7 Cairo tanker blast, 31 dead (25 Nov) \u00b7 Cartagena hostages freed (25 Nov)"
dc2 = "Australia\u2013Solomon Islands pact (25 Nov) \u00b7 UK energy prices +26% (25 Nov) \u00b7 Huawei convicted (24 Nov)"
for ln in (dc1, dc2):
    assert text_w(f_dc, ln) <= 984, "DATE CHECK too wide: %r" % ln
D.text((MX + 6, 64), dc1, font=f_dc, fill=INK)
D.text((MX + 6, 80), dc2, font=f_dc, fill=INK)
for ban in ["COP31", "Shenzhou-24", "Cairo", "Cartagena", "Australia", "+26%", "Huawei"]:
    assert ban in dc1 + dc2, "DATE CHECK missing ban: " + ban

# ---------------- heroes ----------------
HY = [104, 256, 408]
HH = 146
f_kick = F("DejaVuSans-Bold.ttf", 12)
f_head = F("DejaVuSans-Bold.ttf", 21)
f_deck = F("DejaVuSans.ttf", 12)
f_why = F("DejaVuSans.ttf", 11)
f_stat = F("DejaVuSans-Bold.ttf", 13)
for hero, hy in zip(HEROES, HY):
    panel(MX, hy, 1000, HH)
    D.rectangle([MX, hy, RX, hy + 4], fill=hero["color"])
    art_left = hero["art"] != "tanker"  # H1, H3 art left; H2 art right
    ax = MX if art_left else RX - 300
    art = SCENES[hero["art"]](300, HH)
    IMG.paste(art, (ax, hy))
    tx = MX + 314 if art_left else MX + 14
    tw = 1000 - 314 - 14
    kick = "%s \u00b7 %s" % (hero["tag"], hero["place"])
    D.text((tx, hy + 8), kick, font=f_kick, fill=hero["color"])
    tag_x = tx + text_w(f_kick, kick) + 10
    D.text((tag_x, hy + 8), hero["cls"], font=f_kick, fill=RED)
    assert tag_x + text_w(f_kick, hero["cls"]) <= tx + tw, "hero tag overflow"
    assert text_w(f_head, hero["head"]) <= tw, "hero headline too wide: %r" % hero["head"]
    D.text((tx, hy + 28), hero["head"], font=f_head, fill=INK)
    deck_lines = wrap(f_deck, hero["deck"], tw, max_lines=2)
    deck_bottom = draw_lines(D, deck_lines, tx, hy + 56, f_deck, INK, 15)
    why_top = hy + 90
    assert deck_bottom <= why_top, "hero deck runs into WHY box: %r" % hero["deck"]
    D.rectangle([tx, why_top, tx + tw, why_top + 32], fill=(240, 238, 228))
    why_lines = wrap(f_why, hero["why"], tw - 12, max_lines=2)
    why_bottom = draw_lines(D, why_lines, tx + 6, why_top + 3, f_why, INK, 14)
    assert why_bottom <= why_top + 32, "WHY overflows its box"
    stat_y = hy + 128
    assert why_top + 32 <= stat_y, "WHY box touches stat band"
    assert text_w(f_stat, hero["stat"]) <= tw, "hero stat too wide"
    D.text((tx, stat_y), hero["stat"], font=f_stat, fill=hero["color"])

# ---------------- cards 5x2 ----------------
f_ck = F("DejaVuSans-Bold.ttf", 10)
f_ch = F("DejaVuSans-Bold.ttf", 11)
f_cd = F("DejaVuSans.ttf", 9)
f_cs = F("DejaVuSans-Bold.ttf", 9)
CY = [562, 658]
CH = 90
CW = 194
for row, cy in enumerate(CY):
    for col in range(5):
        num, place, cls, head, deck, stat = CARDS[row * 5 + col]
        cx = MX + col * 201
        panel(cx, cy, CW, CH)
        D.rectangle([cx, cy, cx + CW, cy + 3], fill=NAVY2)
        D.text((cx + 8, cy + 7), "%s \u00b7 %s" % (num, place), font=f_ck, fill=NAVY2)
        tagx = cx + 8 + text_w(f_ck, "%s \u00b7 %s" % (num, place)) + 6
        D.text((tagx, cy + 7), cls, font=f_ck, fill=RED)
        assert tagx + text_w(f_ck, cls) <= cx + CW - 6, "card tag overflow: " + place
        hl = wrap(f_ch, head, CW - 16, max_lines=2)
        draw_lines(D, hl, cx + 8, cy + 22, f_ch, INK, 13)
        dl = wrap(f_cd, deck, CW - 16, max_lines=2)
        db = draw_lines(D, dl, cx + 8, cy + 50, f_cd, (60, 58, 52), 11)
        assert db <= cy + 73, "card deck runs into stat: " + place
        assert text_w(f_cs, stat) <= CW - 16, "card stat too wide: " + place
        D.text((cx + 8, cy + 74), stat, font=f_cs, fill=RED)

# ---------------- map + ALSO ----------------
MAP_X, MAP_Y, MAP_W, MAP_H = MX, 772, 466, 194
ALS_X = 490
f_sec = F("DejaVuSans-Bold.ttf", 11)
f_lab = F("DejaVuSans.ttf", 8)
D.text((MAP_X, 754), "WHERE IT HAPPENED \u2014 10 PLACES", font=f_sec, fill=NAVY)
D.text((ALS_X, 754), "ALSO ON THURSDAY \u2014 37 MORE", font=f_sec, fill=NAVY)
panel(MAP_X, MAP_Y, MAP_W, MAP_H, fill=SEA)
def proj(lon, lat):
    return (MAP_X + (lon + 170.0) / 360.0 * MAP_W,
            MAP_Y + (85.0 - lat) / 145.0 * MAP_H)
for poly in LAND_POLYS:
    pts = [proj(lon, lat) for lon, lat in poly]
    D.polygon(pts, fill=LAND, outline=LAND_EDGE)
# dots: assert on land, min distance, per-letter dot-vs-label pixel check
dots = []
for label, lon, lat, nx, ny in PINS:
    assert on_land(lon, lat), "PIN NOT ON LAND: " + label
    px, py = proj(lon, lat)
    dots.append((label, px + nx, py + ny))
for i in range(len(dots)):
    for j in range(i + 1, len(dots)):
        dx = dots[i][1] - dots[j][1]
        dy = dots[i][2] - dots[j][2]
        assert (dx * dx + dy * dy) ** 0.5 >= 12.0, "DOTS TOO CLOSE: %s/%s" % (dots[i][0], dots[j][0])

def char_boxes(font, s, x, y):
    """Per-character bounding boxes for text drawn at (x, y) (top-left anchor)."""
    boxes, cx = [], x
    for ch in s:
        b = font.getbbox(ch)
        w = b[2] - b[0]
        boxes.append((cx + b[0], y + b[1], cx + b[2], y + b[3]))
        cx += w
    return boxes

def rect_circle_clear(box, cx, cy, r):
    nx = max(box[0], min(cx, box[2]))
    ny = max(box[1], min(cy, box[3]))
    return (cx - nx) ** 2 + (cy - ny) ** 2 > r * r

placed = []  # label rects already placed
for idx, (label, px, py) in enumerate(dots):
    lw = text_w(f_lab, label)
    cands = [
        (px + 8, py - 5), (px - 8 - lw, py - 5),
        (px - lw // 2, py - 15), (px - lw // 2, py + 8),
        (px + 8, py - 15), (px - 8 - lw, py - 15),
        (px + 8, py + 8), (px - 8 - lw, py + 8),
    ]
    done = False
    for lx, ly in cands:
        if lx < MAP_X + 2 or lx + lw > MAP_X + MAP_W - 2:
            continue
        if ly < MAP_Y + 2 or ly + 10 > MAP_Y + MAP_H - 2:
            continue
        boxes = char_boxes(f_lab, label, lx, ly)
        ok = True
        for b in boxes:
            for _, dx, dy in dots:
                if not rect_circle_clear(b, dx, dy, 6.0):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        rect = (lx - 2, ly - 2, lx + lw + 2, ly + 10)
        for pr in placed:
            if not (rect[2] < pr[0] or rect[0] > pr[2] or rect[3] < pr[1] or rect[1] > pr[3]):
                ok = False
                break
        if not ok:
            continue
        placed.append(rect)
        D.text((lx, ly), label, font=f_lab, fill=INK)
        done = True
        break
    assert done, "NO CLEAN LABEL PLACEMENT: " + label
for idx, (label, px, py) in enumerate(dots):
    D.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED, outline=(255, 255, 255), width=1)

# ---------------- ALSO (37 items, 2 columns) ----------------
f_also = F("DejaVuSans.ttf", 9)
f_abul = F("DejaVuSans-Bold.ttf", 9)
assert len(ALSO) == 37, "ALSO must be 37 items, got %d" % len(ALSO)
for it in ALSO:
    assert ("[C]" in it) or ("[R]" in it) or ("[CL]" in it), "ALSO item missing tag: " + it
    assert "\u2026" not in it, "ALSO item truncated: " + it
    assert "25 Nov" in it if it.endswith("[CL]") and ("Taylor" in it or "Rodgers" in it or "Khasab" in it or "Tanura" in it) else True
for i, it in enumerate(ALSO):
    col = 0 if i < 19 else 1
    row = i if i < 19 else i - 19
    ax = ALS_X if col == 0 else ALS_X + 262
    ay = 774 + row * 10
    assert text_w(f_also, it) <= 255, "ALSO too wide (%d px): %r" % (text_w(f_also, it), it)
    D.text((ax + 10, ay), it, font=f_also, fill=INK)
    D.text((ax, ay), "\u2022", font=f_abul, fill=RED)

# ---------------- timeline ----------------
f_tl = F("DejaVuSans-Bold.ttf", 9)
f_tlh = F("DejaVuSans-Bold.ttf", 10)
D.line([(MX, 970), (RX, 970)], fill=LINE, width=1)
D.text((MX, 976), "THE DAY IN ORDER", font=f_tlh, fill=NAVY)
hdr_r = MX + text_w(f_tlh, "THE DAY IN ORDER")
slot_x0, slot_w = 178, (RX - 178) / 6.0
for i, item in enumerate(TIMELINE):
    assert len(item) <= 28, "timeline item >28 chars: %r" % item
    iw = text_w(f_tl, item)
    assert iw <= slot_w - 8, "timeline item too wide: %r" % item
    cx = slot_x0 + i * slot_w + (slot_w - iw) / 2
    if i == 0:
        assert cx > hdr_r + 10, "first timeline label hits section header"
    D.text((cx, 976), item, font=f_tl, fill=INK)

# ---------------- footer ----------------
f_ft = F("DejaVuSans.ttf", 9)
fl = "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 Xinhua \u00b7 NPR \u00b7 UKMTO \u00b7 ONS \u00b7 FCC \u2014 all events 26 Nov 2026 unless noted."
fr = "NEWS-IMAGE-20261126 \u00b7 B127"
D.text((MX, 1002), fl, font=f_ft, fill=MUTED)
D.text((RX - text_w(f_ft, fr), 1002), fr, font=f_ft, fill=MUTED)
assert text_w(f_ft, fl) + 20 < RX - text_w(f_ft, fr), "footer overlap"

# ---------------- global content asserts ----------------
ALL_TEXT = " ".join([h["head"] + " " + h["deck"] + " " + h["why"] + " " + h["stat"] for h in HEROES]
                    + [c[3] + " " + c[4] + " " + c[5] for c in CARDS] + ALSO + DATE_CHECK + TIMELINE)
for bad in ["Bangchak", "third senior Hamas official", "Kyiv's Rih"]:
    assert bad not in ALL_TEXT, "FORBIDDEN STRING: " + bad
import re
for num in ["186", "161", "720"]:
    assert re.search(r"\b%s\b" % num, ALL_TEXT) is None, "FORBIDDEN NUMBER: " + num
assert ALL_TEXT.count("Ras Tanura") == 1, "Ras Tanura must appear exactly once"
assert ALL_TEXT.count("Philadelphia") == 1, "Philadelphia must appear exactly once"
assert HEROES[0]["cls"] == "[C]" and HEROES[1]["cls"] == "[CL]" and HEROES[2]["cls"] == "[C]", "hero tags wrong"
for it in ALSO:
    if "25 Nov" in it:
        assert "[CL]" in it, "25 Nov ALSO item must be [CL]: " + it
regions = {c[1] for c in CARDS} | {h["place"] for h in HEROES}
assert len(regions) >= 10, "need >=10 regions, got %d" % len(regions)
assert 3 + len(CARDS) + len(ALSO) == 50, "need 50 stories"

# ---------------- save ----------------
assert IMG.size == (1024, 1024)
IMG.save(OUT, format="PNG")
size = os.path.getsize(OUT)
assert size <= 1048576, "entry.png over 1 MiB: %d" % size
import hashlib
sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
print("entry.png %d bytes sha256=%s regions=%d stories=50" % (size, sha, len(regions)))
