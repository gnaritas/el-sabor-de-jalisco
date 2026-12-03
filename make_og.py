# make_og.py — hand-drawn share-card art for El Sabor de Jalisco (no photos of the shop
# exist yet; nothing invented). 1200x630: oxblood night, papel-picado pennant ribbon,
# marigold bloom + cobalt Talavera arc + red chile accents, fit-word wordmark, NAP line.
import pathlib
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
SERIF = "/System/Library/Fonts/Supplemental/Georgia.ttf"
SERIF_BI = "/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf"
SERIF_B = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
SANS = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)

# oxblood night gradient
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(43 + (58 - 43) * t), int(13 + (18 - 13) * t), int(10 + (16 - 10) * t)))

# papel picado pennant ribbon across the top (triangles hanging from a band)
band_h, tri = 16, 46
d.rectangle([0, 0, W, band_h], fill="#E9A13B")
cols = ["#23508F", "#D9822B", "#B43F2C", "#FFF8EA"]
x = 6
i = 0
while x < W:
    d.polygon([(x, band_h), (x + tri, band_h), (x + tri // 2, band_h + 30)], fill=cols[i % 4])
    x += tri + 10
    i += 1

def F(path, size): return ImageFont.truetype(path, size)
def fit(path, size, text, maxw):
    f = F(path, size)
    while size > 18 and d.textlength(text, font=f) > maxw:
        size -= 2; f = F(path, size)
    return f, size

lx, rx = 52, W - 360   # right ~360px reserved for art

d.text((lx, 88), "OPENING JANUARY 2027 · OLD TOWN SQUARE · WICHITA, KANSAS", font=F(SANS, 21), fill="#E9A13B")

wm = "El Sabor de Jalisco"
f_wm, _ = fit(SERIF_B, 92, wm, rx - lx - 12)
d.text((lx, 128), wm, font=f_wm, fill="#F7EFD8")

rule_w = min(d.textlength(wm, font=f_wm), rx - lx - 12)
d.rectangle([lx, 246, lx + rule_w, 252], fill="#D9822B")

sub = "Tacos de barbacoa (birria) · tortas ahogadas"
f_sub, _ = fit(SERIF_BI, 36, sub, rx - lx - 12)
d.text((lx, 272), sub, font=f_sub, fill="#EEDFC4")
sub2 = "tacos dorados · pozole... y antojitos de Jalisco"
f_sub2, _ = fit(SERIF_BI, 30, sub2, rx - lx - 12)
d.text((lx, 322), sub2, font=f_sub2, fill="#C9A98B")

nap = "325 N. Mead Street · Wichita, Kansas · opening January 2027"
f_nap, _ = fit(SANS, 21, nap, rx - lx - 12)
d.text((lx, 524), nap, font=f_nap, fill="#E9A13B")
d.text((lx, 556), "el-sabor-de-jalisco-demo.up.railway.app", font=F(SANS, 19), fill="#C9A98B")

# ---- right-side art zone (x >= rx)
ax = rx + 60
d.rectangle([rx - 26, 60, rx - 16, H - 60], fill="#B43F2C")   # vertical rule

def vdraw(points, color, w):
    for i in range(len(points) - 1):
        d.line([points[i], points[i + 1]], fill=color, width=w)

# Talavera cobalt arc band
for off, col in [(0, "#23508F"), (9, "#2F6BB4")]:
    d.arc([ax - 40 + off, 70 + off, ax + 290 + off, 400 + off], start=190, end=330, fill=col, width=18)

# marigold bloom: petal rings + centers
cx, cy = ax + 130, 330
for ring, radius, n, count, fill in [(118, 26, 14, 14, "#D9822B"), (78, 20, 10, 10, "#E9A13B")]:
    for k in range(count):
        ang = 2 * 3.14159 * k / n
        ex = cx + ring * 0.62 * __import__("math").cos(ang)
        ey = cy + ring * 0.62 * __import__("math").sin(ang)
        d.ellipse([ex - radius, ey - radius / 2, ex + radius, ey + radius / 2], fill=fill)
    d.ellipse([cx - ring * 0.55, cy - ring * 0.55, cx + ring * 0.55, cy + ring * 0.55], outline=fill, width=6)
d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill="#3A1210", outline="#E9A13B", width=6)

# red chiles: two curved bodies + stems
def chile(cx0, cy0, s, angflip):
    pts = [(cx0, cy0)]
    for j in range(9):
        t = j / 8
        pts.append((cx0 + 4 * j * s, cy0 + (26 - 6 * j) * s * (1 if not angflip else -1) * (1 - 0.12 * j)))
    vdraw(pts, "#B43F2C", int(9 * s))
    d.ellipse([pts[-1][0] - 6, pts[-1][1] - 6, pts[-1][0] + 6, pts[-1][1] + 6], fill="#B43F2C")
    st = pts[-1]
    vdraw([st, (st[0] - 14 * s, st[1] - 16 * s)], "#2F6BB4", int(5 * s))
chile(ax + 30, 470, 1.1, False)
chile(ax + 190, 486, 0.9, True)

img = img.crop((0, 0, W, H))
out = pathlib.Path(__file__).parent / "public" / "og.png"
img.save(out, "PNG")
print("wrote", out, img.size)

# margins
wm_w = d.textlength(wm, font=f_wm)
assert lx + wm_w <= rx - 20, f"wordmark runs into art zone ({lx + wm_w} vs {rx - 20})"
nap_w = d.textlength(nap, font=f_nap)
assert lx + nap_w <= W - 40, f"NAP line overruns ({lx + nap_w} vs {W - 40})"
assert 88 + 24 < 128, "zone overlap"
assert 272 + 44 < 524, "zone overlap 2"
print(f"art layout fit: wordmark={wm_w:.0f} sub={d.textlength(sub, font=f_sub):.0f} nap={nap_w:.0f} left_x={lx} right_x={rx}")
