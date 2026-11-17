"""도면 설명 이미지 생성: PDF 영역 렌더 + 번호 박스 주석 + 범례."""
import fitz
from PIL import Image, ImageDraw, ImageFont

FONT = "C:/Windows/Fonts/malgun.ttf"
FONTB = "C:/Windows/Fonts/malgunbd.ttf"
COL = {"red": (220, 30, 30), "blue": (30, 90, 220), "orange": (235, 130, 0),
       "magenta": (200, 0, 160), "green": (0, 150, 70)}


def font(sz, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, sz)


def render(pdf, page, clip, dpi):
    pix = fitz.open(pdf)[page].get_pixmap(dpi=dpi, clip=fitz.Rect(*clip))
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def panel(pdf, page, clip, dpi, shapes, title=None, strip=None):
    """shapes: dict(kind=rect|line|num, pt=(...), color, n, dash, fill). strip: (page, clip) 그리드 버블 띠."""
    k = dpi / 72
    im = render(pdf, page, clip, dpi).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    X = lambda x: (x - clip[0]) * k
    Y = lambda y: (y - clip[1]) * k
    for s in shapes:
        c = COL[s.get("color", "red")]
        if s["kind"] == "rect":
            x0, y0, x1, y1 = s["pt"]
            box = [X(x0), Y(y0), X(x1), Y(y1)]
            if s.get("fill", True):
                d.rectangle(box, fill=c + (40,))
            if s.get("dash"):
                _dash_rect(d, box, c, max(3, int(dpi / 50)))
            else:
                d.rectangle(box, outline=c + (255,), width=max(3, int(dpi / 50)))
        elif s["kind"] == "line":
            x0, y0, x1, y1 = s["pt"]
            d.line([X(x0), Y(y0), X(x1), Y(y1)], fill=c + (255,), width=max(6, int(dpi / 22)))
    im = Image.alpha_composite(im, ov)
    d = ImageDraw.Draw(im)
    r = 24
    for s in shapes:
        if s.get("n"):
            c = COL[s.get("color", "red")]
            x, y = s.get("at") or (s["pt"][0], s["pt"][1])
            cx, cy = X(x), Y(y)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c, outline=(255, 255, 255), width=3)
            f = font(int(r * 1.3), True)
            t = str(s["n"])
            w = d.textlength(t, font=f)
            d.text((cx - w / 2, cy - r * 0.85), t, fill="white", font=f)
    im = im.convert("RGB")
    if strip:
        sp, sclip = strip
        st = render(pdf, sp, sclip, dpi)
        both = Image.new("RGB", (im.width, st.height + im.height), "white")
        both.paste(st, (0, 0)); both.paste(im, (0, st.height))
        im = both
    if title:
        f = font(30, True)
        h = int(f.size * 1.8)
        t = Image.new("RGB", (im.width, h + im.height), "white")
        dd = ImageDraw.Draw(t)
        dd.rectangle([0, 0, im.width, h], fill=(240, 240, 232))
        dd.text((12, h * 0.18), title, fill=(20, 20, 20), font=f)
        t.paste(im, (0, h))
        im = t
    return im


def _dash_rect(d, box, c, w, seg=18):
    x0, y0, x1, y1 = box
    for (a, b) in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
        L = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
        n = max(1, int(L // seg))
        for i in range(0, n, 2):
            p = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)
            q = (a[0] + (b[0] - a[0]) * min(i + 1, n) / n, a[1] + (b[1] - a[1]) * min(i + 1, n) / n)
            d.line([p, q], fill=c + (255,), width=w)


def hstack(ims, gap=16):
    h = max(i.height for i in ims)
    out = Image.new("RGB", (sum(i.width for i in ims) + gap * (len(ims) - 1), h), "white")
    x = 0
    for i in ims:
        out.paste(i, (x, 0)); x += i.width + gap
    return out


def vstack(ims, gap=16):
    w = max(i.width for i in ims)
    out = Image.new("RGB", (w, sum(i.height for i in ims) + gap * (len(ims) - 1)), "white")
    y = 0
    for i in ims:
        out.paste(i, (0, y)); y += i.height + gap
    return out


def with_legend(im, header, items, conclusion=None, width=None):
    """items: [(n, color, text)]"""
    W = width or im.width
    f, fb = font(26), font(30, True)
    pad = 18
    d0 = ImageDraw.Draw(Image.new("RGB", (10, 10)))

    def wrap(t, f, maxw):
        lines, cur = [], ""
        for ch in t:
            if d0.textlength(cur + ch, font=f) > maxw:
                lines.append(cur); cur = ch
            else:
                cur += ch
        return lines + ([cur] if cur else [])
    rows = []
    for n, c, t in items:
        rows.append((n, c, wrap(t, f, W - pad * 2 - 60)))
    concl = wrap(conclusion, fb, W - pad * 2) if conclusion else []
    hl = wrap(header, fb, W - pad * 2)
    lh = 38
    H = pad + len(hl) * 42 + 10 + sum(len(r[2]) * lh + 8 for r in rows) + (len(concl) * 42 + 20 if concl else 0) + pad
    leg = Image.new("RGB", (W, H), (250, 250, 247))
    d = ImageDraw.Draw(leg)
    y = pad
    for l in hl:
        d.text((pad, y), l, fill=(10, 10, 10), font=fb); y += 42
    y += 10
    for n, c, ls in rows:
        r = 15
        d.ellipse([pad, y + 4, pad + 2 * r, y + 4 + 2 * r], fill=COL[c])
        t = str(n); w = d.textlength(t, font=font(20, True))
        d.text((pad + r - w / 2, y + 6), t, fill="white", font=font(20, True))
        for l in ls:
            d.text((pad + 50, y), l, fill=(30, 30, 30), font=f); y += lh
        y += 8
    if concl:
        y += 10
        d.rectangle([pad - 6, y - 6, W - pad + 6, y + len(concl) * 42 + 4], fill=(255, 240, 225))
        for l in concl:
            d.text((pad, y), l, fill=(150, 40, 0), font=fb); y += 42
    out = Image.new("RGB", (W, im.height + H), "white")
    out.paste(im, ((W - im.width) // 2, 0)); out.paste(leg, (0, im.height))
    return out
