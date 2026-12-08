"""Draw the map for the slide "Wheat imports in 1899: countries and ports" (#jim-wheat-ports).

Joins two Open Empire tables (spark-drive-archive, layer2_llm/urquhart_1910/):
  cust4_1899_flows.tsv            the 1899 CUST 4 import ledger: one row per origin and commodity, with a value
  cust4_1899_supplying_ports.tsv  the ports of that origin that Urquhart (1910) lists as exporting the same goods

Each origin with at least MIN_SHARE of the commodity is one station, joined to the United Kingdom by a line whose
width grows with the declared value (square-root scale). The station then fans out to its ports: a filled dot
where Urquhart's list names the commodity itself, a hollow dot where it names related goods of the same group.
The station sits a short way from the mean position of its ports, towards the United Kingdom; lines are not sea
routes.

Writes sections/_jim-wheat-ports-map.html (an SVG, included by sections/_4-jim-close.qmd) and prints the figures
the slide and its notes quote.

usage: python3 scripts/build_trade_ports_map.py [path to spark-drive-archive]
"""
import csv, math, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OE = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/spark-drive-archive")
DATA = os.path.join(OE, "layer2_llm", "urquhart_1910")
OUT = os.path.join(ROOT, "sections", "_jim-wheat-ports-map.html")

CONCEPT = "Wheat"
MIN_SHARE = 0.01
STRONG = ("same_concept", "term_covers_group", "same_group")

# The world map (images/world-land.svg) is Web Mercator on a 1024 x 1024 square. The slide shows a 16:9 window of it
# (about 137 W to 159 E, 70 N to 48 S), 842 units wide and drawn 800 px wide, so 25.3 units of type is 24 px.
WORLD, LEFT, TOP, W, H = 1024, 122, 205, 842, 474
SHIFT = 46      # a station sits this far from the middle of its ports, on the way to the United Kingdom
TYPE, LEAD = 25.3, 27

# For each ledger origin: its short label; where the label's first baseline starts (x, y, text-anchor); whether the
# value goes on a second line; an optional station position as an offset from the middle of its ports (otherwise
# SHIFT towards the United Kingdom); and which way its line bows (1 towards the top of the map, -1 away).
LABELS = {
    "united states of america ports on the atlantic": ("USA, Atlantic", (196, 228, "start"), 2, None, 1),
    "argentine republic including the atlantic coast of patagonia": ("Argentina", (226, 362, "end"), 2, None, -1),
    "united states of america ports on the pacific": ("USA, Pacific", (8, 250, "start"), 2, None, 1),
    "bombay": ("Bombay", (560, 264, "end"), 2, None, 1),
    "canada ports on the atlantic": ("Canada, Atlantic", (176, 98, "middle"), 2, None, 1),
    "bengal": ("Bengal", (652, 182, "start"), 2, None, 1),
    "russia southern ports": ("Russia, south", (492, 128, "start"), 1, None, 1),
    "australasia victoria": ("Victoria", (834, 462, "end"), 1, (-6, -46), 1),
    "australasia south australia including northern territory": ("South Australia", (734, 380, "end"), 2, None, 1),
}
UK = (-0.1, 51.5)
LEGEND = (500, 50)   # top right, over northern Asia, where no flow or port is drawn


def rows(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"))


def xy(lon, lat):
    y = 512 * (1 - math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) / math.pi)
    return (lon + 180) / 360 * WORLD - LEFT, y - TOP


def key(s):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", s.lower())).strip()


flows = [r for r in rows("cust4_1899_flows.tsv") if r["concept_label"] == CONCEPT]
total = sum(float(r["value_pounds"]) for r in flows)
chosen = sorted((r for r in flows if float(r["share_of_uk_imports_of_concept"]) >= MIN_SHARE),
                key=lambda r: -float(r["value_pounds"]))
ports = [r for r in rows("cust4_1899_supplying_ports.tsv")
         if r["concept_label"] == CONCEPT and r["match_level"] in STRONG]

origins, listed, drawn, levels = [], set(), set(), Counter()
for r in chosen:
    mine = [p for p in ports if p["origin_key"] == r["origin_key"]]
    placed = [p for p in mine if p["lat"] and p["lon"]]
    for p in mine:
        if p["urquhart_id"] not in listed:
            levels["names it" if p["match_level"] == "same_concept" else "names related goods"] += 1
        listed.add(p["urquhart_id"])
    drawn |= {p["urquhart_id"] for p in placed}
    pts = [xy(float(p["lon"]), float(p["lat"])) for p in placed]
    cx, cy = sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)
    label = LABELS.get(key(r["origin_key"]))
    if not label:
        sys.exit(f"No label set for origin: {r['origin_key']!r} (add it to LABELS)")
    name, at, lines, offset, bow = label
    if offset:
        cx, cy = cx + offset[0], cy + offset[1]
    else:
        ux, uy = xy(*UK)
        d = math.hypot(ux - cx, uy - cy)
        cx, cy = cx + (ux - cx) / d * SHIFT, cy + (uy - cy) / d * SHIFT
    origins.append(dict(name=name, at=at, lines=lines, bow=bow, value=float(r["value_pounds"]), node=(cx, cy),
                        ports=[(x, y, p["match_level"] == "same_concept") for (x, y), p in zip(pts, placed)]))

vmax = max(o["value"] for o in origins)
ux, uy = xy(*UK)

land = re.search(r'<path d="([^"]+)"', open(os.path.join(ROOT, "images", "world-land.svg")).read()).group(1)

out = []
a = out.append
a(f'<svg class="motion-map trade-map" viewBox="0 0 {W} {H}" role="img" aria-label="World map of the United '
  f"Kingdom's wheat imports in 1899. Lines join {len(origins)} origins named in the customs ledger to the United "
  f'Kingdom, widest for the Atlantic ports of the United States. Each origin fans out to the ports that a 1910 '
  f'shipping guide lists as exporting wheat or other grain: {len(drawn)} ports in all.">')
a("<style>"
  ".trade-map .land{fill:var(--panel)}"
  ".trade-map .flow{fill:none;stroke:var(--line-b);stroke-linecap:round}"
  ".trade-map .spoke{stroke:var(--line-b);stroke-width:1.5;opacity:.8}"
  ".trade-map .port{fill:var(--emphasis);stroke:var(--bg);stroke-width:1}"
  ".trade-map .port.rel{fill:var(--bg);stroke:var(--emphasis);stroke-width:2}"
  ".trade-map .stn{fill:var(--bg);stroke:var(--line-b);stroke-width:3}"
  ".trade-map text{font-size:{TYPE}px;paint-order:stroke;stroke:var(--bg);stroke-width:6px;stroke-linejoin:round}"
  ".trade-map text .v{fill:var(--second)}"
  ".trade-map .uk{font-weight:700;fill:var(--title)}"
  "</style>".replace("{TYPE}", str(TYPE)))
a(f'<path class="land" transform="translate(-{LEFT} -{TOP})" d="{land}"/>')

T_FLOW, STEP, T_PORT = 1000, 450, 1000 + 450 * len(origins) + 1400
for i, o in enumerate(origins):
    x, y = o["node"]
    mx, my, d = (x + ux) / 2, (y + uy) / 2, math.hypot(x - ux, y - uy)
    nx, ny = (uy - y) / d, (x - ux) / d
    if ny > 0:
        nx, ny = -nx, -ny                                   # bow every line towards the top of the map
    k = 0.13 * d * o["bow"]
    wdt = 2 + 9 * math.sqrt(o["value"] / vmax)
    a(f'<path class="flow draw" pathLength="1" data-at="{T_FLOW + i * STEP}" stroke-width="{wdt:.1f}" '
      f'd="M{x:.1f} {y:.1f} Q{mx + nx * k:.1f} {my + ny * k:.1f} {ux:.1f} {uy:.1f}"/>')
for i, o in enumerate(origins):
    x, y = o["node"]
    a(f'<g data-at="{T_PORT + i * STEP}">')
    for px, py, _ in o["ports"]:
        a(f'<path class="spoke" d="M{x:.1f} {y:.1f} L{px:.1f} {py:.1f}"/>')
    for px, py, exact in sorted(o["ports"], key=lambda p: p[2]):
        a(f'<circle class="port{"" if exact else " rel"}" cx="{px:.1f}" cy="{py:.1f}" r="{4.5 if exact else 3.5}"/>')
    a("</g>")
for i, o in enumerate(origins):
    x, y = o["node"]
    tx, ty, anchor = o["at"]
    value = f'£{o["value"] / 1e6:.1f}M'
    value = (f' <tspan class="v">{value}</tspan>' if o["lines"] == 1
             else f'<tspan class="v" x="{tx}" dy="{LEAD}">{value}</tspan>')
    a(f'<g data-at="{T_FLOW + i * STEP + 500}"><circle class="stn" cx="{x:.1f}" cy="{y:.1f}" r="7"/>'
      f'<text x="{tx}" y="{ty}" text-anchor="{anchor}">{o["name"]}{value}</text></g>')
a(f'<g data-at="400"><circle class="stn" cx="{ux:.1f}" cy="{uy:.1f}" r="9"/>'
  f'<text class="uk" x="{ux:.1f}" y="{uy - 27:.1f}" text-anchor="middle">United Kingdom</text></g>')
lx, ly = LEGEND
a(f'<g data-at="{T_PORT}"><circle class="port" cx="{lx}" cy="{ly - 9}" r="6"/>'
  f'<text x="{lx + 16}" y="{ly}">port listed for wheat</text>'
  f'<circle class="port rel" cx="{lx}" cy="{ly + 25}" r="5"/>'
  f'<text x="{lx + 16}" y="{ly + 34}">for other grain or flour</text></g>')
a("</svg>")
open(OUT, "w", encoding="utf-8").write("\n".join(out) + "\n")

share = sum(o["value"] for o in origins) / total
print(f"{CONCEPT}, 1899: £{total:,.0f} from {len(flows)} origins in the ledger")
print(f"origins drawn (each {MIN_SHARE:.0%} or more of the value): {len(origins)}, together {share:.1%} of the value")
print(f"ports listed for these origins: {len(listed)} ({dict(levels)}); with a printed position, drawn: {len(drawn)}")
for o in origins:
    exact = sum(1 for p in o["ports"] if p[2])
    print(f"  station at {o['node'][0]:5.0f},{o['node'][1]:4.0f}  {o['name']:18} £{o['value']:>11,.0f}  {o['value'] / total:5.1%}  ports drawn {len(o['ports']):>2} (naming wheat: {exact})")
print("wrote", os.path.relpath(OUT, ROOT), f"({os.path.getsize(OUT) / 1024:.0f} KB)")
