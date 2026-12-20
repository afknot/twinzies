# Draws the Twinzies, Tasties and Makeshift skill logos: graphite marks on flat tiles, on the
# same 34-unit grid, 3-unit stroke and tile shape as Discernery, Peddlery and Loupe.
# Usage: python3 make_logos.py <out-dir>
import math, sys
INK = "#15171C"
# Twinzies, Tasties, Makeshift tiles
TILES = {"twinzies": "#7FA8FF", "tasties": "#FF6F98", "makeshift": "#3CCFAE"}

def core():
    # The sub-family element: a solid square core, 7 units, dead centre of the 34-unit grid.
    # Discernery, Peddlery and Loupe carry a round core; the skills carry this square one.
    return f'<rect x="13.5" y="13.5" width="7" height="7" fill="{INK}"/>'

S = f'fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="square" stroke-linejoin="miter"'

def twinzies():
    # Two equal rings, the real user and the twin, overlapping; the core sits where they meet.
    return (f'<circle cx="13.5" cy="17" r="10.5" {S}/>'
            f'<circle cx="20.5" cy="17" r="10.5" {S}/>' + core())

def tasties():
    # Selection corners (drag around the part you like) with one corner bitten off.
    a, b, L = 3, 31, 8
    p = (f'M{a},{a+L} V{a} H{a+L} '
         f'M{a},{b-L} V{b} H{a+L} '
         f'M{b-L},{b} H{b} V{b-L} '
         f'M{b-L},{a} H{b-6} A6,6 0 0 0 {b},{a+6} V{a+L}')  # the bitten corner
    return f'<path d="{p}" {S}/>' + core()

def makeshift():
    # A hex nut: hardware you already own, the build block inside.
    r = 14
    pts = [(17 + r*math.cos(math.radians(60*i)), 17 + r*math.sin(math.radians(60*i))) for i in range(6)]
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"
    return f'<path d="{d}" {S}/>' + core()

MARKS = {"twinzies": twinzies, "tasties": tasties, "makeshift": makeshift}

def mark_svg(name, color=INK):
    body = MARKS[name]().replace(INK, color)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" width="34" height="34" '
            f'role="img" aria-label="{name.capitalize()}">{body}</svg>')

def icon_svg(name):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024" '
            f'role="img" aria-label="{name.capitalize()} icon"><rect width="1024" height="1024" rx="235.5" '
            f'fill="{TILES[name]}"/><svg x="204.8" y="204.8" width="614.4" height="614.4" viewBox="0 0 34 34">'
            f'{MARKS[name]()}</svg></svg>')

if __name__ == "__main__":
    out = sys.argv[1]
    for n in MARKS:
        open(f"{out}/{n}-icon.svg", "w").write(icon_svg(n))
        open(f"{out}/{n}-mark.svg", "w").write(mark_svg(n))
        open(f"{out}/{n}-mark-on-dark.svg", "w").write(mark_svg(n, "#FFFFFF"))
