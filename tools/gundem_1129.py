"""PUDRA GÜNDEM — Advent takvimi açılıyor: kutudaki "değer" gerçek mi? (29 Kasım 2026; yayın 29 Kasım 18:00).
Kaynaklar: Brewtiful Living (19 Kasım 2026, MoneySavingExpert sayımına dayanarak), Insightios araştırması (Ekim 2026),
Cosmopolitan / Yahoo Shopping (18 Kasım 2026), TODAY Shop (25 Kasım 2026)."""
from anim import *
import sys, os
W, H = 1080, 1350
OUT = 'out_1129'; os.makedirs(OUT, exist_ok=True)
BLACK = (22, 14, 18)
GREEN = (70, 140, 96)
GOLD = (232, 180, 90)


def lerp(a, b, u):
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def blobs(c, t, col, pos=(W - 110, 1120), R=380):
    d = ImageDraw.Draw(c); s = ease(t / 0.7); p = math.sin(t * 1.4) * 14
    r = int(R * s); d.ellipse([pos[0] - r - p, pos[1] - r - p, pos[0] + r + p, pos[1] + r + p], fill=col)


def footer(c, i, col):
    text_a(c, (70, 1290), 'PUDRA DERGİ', F(BOLD, 22), col, 1)
    text_a(c, (W - 70, 1288), f'{i}/5', F(MED, 24), col, 1, anchor='ra')


# ---------- illüstrasyonlar
def advent(c, t, cx, cy, s, k=1.0, box=BERRY, door=PINK):
    """Advent takvimi kutusu: 3x3 numaralı kapı, kapılar sırayla açılıp içinden minik ürün görünüyor."""
    if k <= 0.02: return
    s = s * k; d = ImageDraw.Draw(c)
    w, h = 260 * s, 300 * s
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], radius=int(30 * s), fill=box)
    # kurdele
    d.rectangle([cx - 18 * s, cy - h, cx + 18 * s, cy + h], fill=GOLD)
    d.ellipse([cx - 70 * s, cy - h - 50 * s, cx - 6 * s, cy - h + 14 * s], outline=GOLD, width=max(3, int(14 * s)))
    d.ellipse([cx + 6 * s, cy - h - 50 * s, cx + 70 * s, cy - h + 14 * s], outline=GOLD, width=max(3, int(14 * s)))
    d.ellipse([cx - 20 * s, cy - h - 22 * s, cx + 20 * s, cy - h + 18 * s], fill=GOLD)
    nums = [1, 7, 12, 3, 24, 9, 18, 5, 15]
    cw, ch = 130 * s, 150 * s
    gx0 = cx - 1.5 * cw - 20 * s; gy0 = cy - 1.5 * ch - 20 * s
    ph = t % 6.0
    for j, n in enumerate(nums):
        col_, row = j % 3, j // 3
        x0 = gx0 + col_ * (cw + 20 * s); y0 = gy0 + row * (ch + 20 * s)
        x1, y1 = x0 + cw, y0 + ch
        # iç (açılınca görünen)
        d.rounded_rectangle([x0, y0, x1, y1], radius=int(16 * s), fill=PLUM)
        icol = [RED, PINK, CREAM][j % 3]
        mx = (x0 + x1) / 2
        d.rounded_rectangle([mx - 18 * s, y1 - 70 * s, mx + 18 * s, y1 - 16 * s], radius=int(8 * s), fill=icol)
        d.rounded_rectangle([mx - 9 * s, y1 - 88 * s, mx + 9 * s, y1 - 68 * s], radius=int(4 * s), fill=GOLD)
        # kapı açılma oranı
        st = 0.6 + j * 0.45
        u = max(0.0, min(1.0, (ph - st) / 0.35))
        if j % 2 == 1: u = 0  # yarısı kapalı kalır
        dw = cw * (1 - 0.85 * u)
        d.rounded_rectangle([x0, y0, x0 + dw, y1], radius=int(16 * s), fill=lerp(door, box, 0.15 * u))
        if dw > cw * 0.5:
            d.text((x0 + dw / 2, y0 + ch / 2 + 20 * s), str(n), font=F(BOLD, max(10, int(54 * s))), fill=box, anchor='ms')
    sparkle(d, cx + w + 30 * s, cy - h + 20 * s, (20 + 6 * math.sin(t * 5)) * s, GOLD)


def tag(c, t, cx, cy, s, k=1.0, label='DEĞER', val='1000', col=CREAM, ink=PLUM, strike=True):
    """İpte sallanan fiyat etiketi; üzerindeki rakam üstü çiziliyor."""
    if k <= 0.02: return
    s = s * k
    pw, ph = int(360 * s), int(260 * s)
    g = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.polygon([(60 * s, 40 * s), (pw - 10 * s, 40 * s), (pw - 10 * s, ph - 10 * s), (60 * s, ph - 10 * s), (10 * s, ph / 2 + 15 * s)], fill=col)
    gd.ellipse([40 * s, ph / 2 + 3 * s, 64 * s, ph / 2 + 27 * s], fill=ink)
    gd.text((pw / 2 + 30 * s, 110 * s), label, font=F(BOLD, max(10, int(34 * s))), fill=ink, anchor='ms')
    gd.text((pw / 2 + 30 * s, 195 * s), val, font=F(BOLD, max(10, int(70 * s))), fill=ink, anchor='ms')
    u = max(0.0, min(1.0, ((t % 5.0) - 1.2) / 0.5)) if strike else 0
    if u > 0:
        x0 = 100 * s; x1 = x0 + (pw - 140 * s) * u
        gd.line([(x0, 190 * s), (x1, 150 * s)], fill=RED, width=max(3, int(12 * s)))
    ang = math.sin(t * 2.2) * 8
    g = g.rotate(ang, center=(20 * s, ph / 2 + 15 * s), resample=Image.BICUBIC)
    d = ImageDraw.Draw(c)
    d.line([(cx - 120 * s, cy - 160 * s), (cx - pw / 2 + 40 * s, cy + 15 * s)], fill=col, width=max(2, int(5 * s)))
    c.paste(g, (int(cx - pw / 2), int(cy - ph / 2)), g)


def scale_(c, t, cx, cy, s, k=1.0, col=CREAM):
    """Terazi: solda çok sayıda mini, sağda tek tam boy ürün; kefeler sallanıp dengeye geliyor."""
    if k <= 0.02: return
    s = s * k; d = ImageDraw.Draw(c)
    ang = math.sin(t * 1.6) * 0.12 * math.exp(-0.15 * t) + 0.02
    L = 230 * s
    top = (cx, cy - 170 * s)
    d.rounded_rectangle([cx - 12 * s, cy - 170 * s, cx + 12 * s, cy + 140 * s], radius=int(8 * s), fill=col)
    d.rounded_rectangle([cx - 110 * s, cy + 130 * s, cx + 110 * s, cy + 160 * s], radius=int(14 * s), fill=col)
    lx, ly = cx - L * math.cos(ang), top[1] + L * math.sin(ang)
    rx, ry = cx + L * math.cos(ang), top[1] - L * math.sin(ang)
    d.line([(lx, ly), (rx, ry)], fill=col, width=max(3, int(12 * s)))
    d.ellipse([cx - 22 * s, top[1] - 22 * s, cx + 22 * s, top[1] + 22 * s], fill=GOLD)
    for (px, py, side) in [(lx, ly, 0), (rx, ry, 1)]:
        pyb = py + 120 * s
        d.line([(px, py), (px - 70 * s, pyb)], fill=col, width=max(2, int(4 * s)))
        d.line([(px, py), (px + 70 * s, pyb)], fill=col, width=max(2, int(4 * s)))
        d.pieslice([px - 90 * s, pyb - 30 * s, px + 90 * s, pyb + 40 * s], 0, 180, fill=col)
        if side == 0:
            for j in range(5):
                mx = px - 64 * s + j * 32 * s
                hh = (34 + 10 * (j % 2)) * s
                d.rounded_rectangle([mx - 11 * s, pyb + 4 * s - hh, mx + 11 * s, pyb + 4 * s], radius=int(5 * s), fill=[PINK, RED, GOLD][j % 3])
        else:
            d.rounded_rectangle([px - 34 * s, pyb + 4 * s - 120 * s, px + 34 * s, pyb + 4 * s], radius=int(14 * s), fill=RED)
            d.rounded_rectangle([px - 16 * s, pyb + 4 * s - 150 * s, px + 16 * s, pyb + 4 * s - 116 * s], radius=int(6 * s), fill=PLUM)


def meter(c, t, cx, cy, s, k=1.0, ink=PLUM):
    """Yarım daire değer göstergesi: kırmızı (geç) / sarı (seviyorsan) / yeşil (al); ibre yeşile gidip geliyor."""
    if k <= 0.02: return
    s = s * k; d = ImageDraw.Draw(c)
    R = 200 * s
    zones = [(180, 240, RED), (240, 300, GOLD), (300, 360, GREEN)]
    for a0, a1, col in zones:
        d.pieslice([cx - R, cy - R, cx + R, cy + R], a0, a1, fill=col)
    r2 = R * 0.62
    d.pieslice([cx - r2, cy - r2, cx + r2, cy + r2], 180, 360, fill=CREAM)
    for lab, a in [('GEÇ', 210), ('BELKİ', 270), ('AL', 330)]:
        rr = R * 0.81; ra = math.radians(a)
        d.text((cx + rr * math.cos(ra), cy + rr * math.sin(ra) + 10 * s), lab, font=F(BOLD, max(10, int(26 * s))), fill=CREAM, anchor='ms')
    u = 0.5 + 0.5 * math.sin(t * 1.3 - 1.2)
    a = math.radians(200 + 135 * ease(min(1, t / 1.5)) * (0.8 + 0.2 * u))
    d.line([(cx, cy), (cx + R * 0.9 * math.cos(a), cy + R * 0.9 * math.sin(a))], fill=ink, width=max(3, int(12 * s)))
    d.ellipse([cx - 22 * s, cy - 22 * s, cx + 22 * s, cy + 22 * s], fill=ink)


def tick(d, x, y, s, col):
    d.line([(x, y + 14 * s), (x + 12 * s, y + 27 * s), (x + 32 * s, y)], fill=col, width=max(3, int(8 * s)), joint='curve')


def cross(d, x, y, s, col):
    d.line([(x, y), (x + 26 * s, y + 26 * s)], fill=col, width=max(3, int(8 * s)))
    d.line([(x + 26 * s, y), (x, y + 26 * s)], fill=col, width=max(3, int(8 * s)))


# ---------- 1 · KAPAK
def p1(t):
    c = Image.new('RGB', (W, H), PLUM); d = ImageDraw.Draw(c)
    blobs(c, t, BERRY, (W - 40, 1180), 440)
    dots(d, 880, 230, 4, 3, 44, 6, (78, 44, 62))
    sticker(c, (390, 250), 'PUDRA GÜNDEM · 1 ARALIK', F(BOLD, 28), PINK, PLUM, -4, back((t - 0.1) / 0.4))
    for txt, font, y, st, col in [('Advent takvimi', F(BOLD, 100), 316, 0.3, CREAM),
                                  ('açılıyor.', F(BOLD, 100), 428, 0.5, CREAM),
                                  ('Kutudaki “değer” gerçek mi?', F(ACC, 64), 556, 0.75, PINK)]:
        a = ease((t - st) / 0.5); text_a(c, (66, y), txt, font, col, a, int(36 * (1 - a)))
    a = ease((t - 1.3) / 0.5)
    text_a(c, (70, 680), 'Almadan önce 1 dakikalık', F(MED, 36), CREAM, a)
    text_a(c, (70, 730), 'hesap testi.', F(MED, 36), CREAM, a)
    advent(c, t, 760, 1010, 0.62, 1.0, RED)
    a = ease((t - 2.0) / 0.4)
    if a > 0:
        sticker(c, (190, 930), 'Kaydet', F(BOLD, 42), RED, CREAM, -6, back((t - 2.0) / 0.4), 34, 14)
        text_a(c, (70 + int(8 * math.sin(t * 6)), 1230), 'kaydır  ›', F(BOLD, 38), CREAM, a)
    sparkle(d, 300, 1090, 24 + 6 * math.sin(t * 4), PINK)
    sparkle(d, 1010, 640, 18 + 5 * math.sin(t * 5 + 1), CREAM)
    logo(c, 'A'); return c


def p1_cover(t):
    # Instagram ızgara kapağı = ilk videonun İLK karesi; 0. saniyede tam dolu.
    return p1(t + 3.5)


# ---------- 2 · NE OLDU?
def p2(t):
    c = Image.new('RGB', (W, H), PINK); d = ImageDraw.Draw(c)
    blobs(c, t, (236, 170, 192), (W - 80, 1210), 330)
    sticker(c, (W - 250, 110), 'NE OLDU?', F(BOLD, 30), PLUM, CREAM, 5, back((t - 0.2) / 0.4))
    a = ease((t - 0.25) / 0.5); text_a(c, (70, 200), 'Takvimler', F(BOLD, 96), PLUM, a, int(28 * (1 - a)))
    a = ease((t - 0.45) / 0.5); text_a(c, (70, 305), 'kapışılıyor.', F(ACC, 96), BERRY, a, int(28 * (1 - a)))
    a = ease((t - 0.9) / 0.5); y = 460
    body = 'Güzellik advent takvimleri 1 Aralık gelmeden tükeniyor, birçoğu indirimde. Ama kutunun üstündeki “toplam değer” her zaman doğruyu söylemiyor.'
    for ln in wrap(F(REG, 34), body, 640):
        text_a(c, (72, y), ln, F(REG, 34), PLUM, a); y += 48
    y += 30
    items = ['İngiltere’de ürünler tek tek sayıldı: markaların değer iddiaları %4 ile %28 arası fazla çıktı.',
             'Binlerce alıcı yorumu incelendi: takvimine “değdi” diyen yalnızca 5’te 1.']
    for j, it in enumerate(items):
        s = ease((t - 1.6 - j * 0.4) / 0.45)
        if s <= 0: continue
        x = 72 - int(50 * (1 - s))
        d.ellipse([x, y + 8, x + 26, y + 34], fill=RED)
        yy = y
        for ln in wrap(F(MED, 32), it, 520):
            text_a(c, (x + 44, yy), ln, F(MED, 32), PLUM, s); yy += 44
        y = yy + 20
    tag(c, t, 880, 1130, 0.75, back((t - 0.7) / 0.5), 'DEĞER', '%100', CREAM, PLUM)
    footer(c, 2, PLUM)
    logo(c, 'B'); return c


# ---------- 3 · SANA NE DEMEK?
def p3(t):
    c = Image.new('RGB', (W, H), BERRY); d = ImageDraw.Draw(c)
    blobs(c, t, (112, 10, 56), (W - 80, 1210), 330)
    sticker(c, (W - 290, 110), 'SANA NE DEMEK?', F(BOLD, 30), PINK, PLUM, 5, back((t - 0.2) / 0.4))
    a = ease((t - 0.25) / 0.5); text_a(c, (70, 200), 'Değer başka,', F(BOLD, 92), CREAM, a, int(28 * (1 - a)))
    a = ease((t - 0.45) / 0.5); text_a(c, (70, 302), 'kullanmak başka.', F(ACC, 88), PINK, a, int(28 * (1 - a)))
    a = ease((t - 0.9) / 0.5); y = 450
    body = 'Her mini, her cımbız, her kese “değer”e ekleniyor. Senin için tek önemli rakam: gerçekten kullanacaklarının toplamı.'
    for ln in wrap(F(REG, 34), body, 640):
        text_a(c, (72, y), ln, F(REG, 34), CREAM, a); y += 48
    k = back((t - 1.6) / 0.5)
    if k > 0.02:
        tip = 'Tonu sana uymayan ruj, zaten dolabında olan serum, aksesuar… Bunları hesaptan çıkar.'
        lines = wrap(F(MED, 32), tip, 520)
        bh = 90 + len(lines) * 44
        box = Image.new('RGBA', (600, bh + 10), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
        bd.rounded_rectangle([0, 0, 590, bh], radius=34, fill=PINK)
        bd.text((34, 28), 'PUDRA DİYOR Kİ', font=F(BOLD, 26), fill=BERRY)
        yy = 70
        for ln in lines: bd.text((34, yy), ln, font=F(MED, 32), fill=PLUM); yy += 44
        if k != 1: box = box.resize((max(1, int(600 * k)), max(1, int((bh + 10) * k))))
        c.paste(box, (66, y + 34), box)
    scale_(c, t, 770, 1080, 0.8, back((t - 0.7) / 0.5), CREAM)
    sparkle(d, 990, 420, 22 + 6 * math.sin(t * 4), PINK)
    footer(c, 3, CREAM)
    logo(c, 'A'); return c


# ---------- 4 · 1 DAKİKALIK TEST
def p4(t):
    c = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(c)
    blobs(c, t, PINK, (W - 60, 1230), 300)
    sticker(c, (W - 300, 110), '1 DAKİKALIK TEST', F(BOLD, 30), BERRY, CREAM, 5, back((t - 0.2) / 0.4))
    a = ease((t - 0.25) / 0.5); text_a(c, (70, 196), 'Kullanacakların', F(BOLD, 84), PLUM, a, int(28 * (1 - a)))
    a = ease((t - 0.45) / 0.5); text_a(c, (70, 290), 'fiyatın kaç katı?', F(ACC, 84), BERRY, a, int(28 * (1 - a)))
    y = 440
    rows = [(GREEN, '2 katı ya da fazlası', 'Al.'),
            (GOLD, '1 ile 2 katı arası', 'Markayı seviyorsan al.'),
            (RED, 'Fiyatın altında', 'Geç, tek tam boy al.')]
    for j, (col, a1, a2) in enumerate(rows):
        s = ease((t - 0.9 - j * 0.35) / 0.45)
        if s > 0:
            x = 70 - int(60 * (1 - s))
            d.rounded_rectangle([x, y, x + 640, y + 112], radius=30, fill=col)
            d.text((x + 34, y + 46), a1, font=F(MED, 28), fill=CREAM, anchor='ls')
            d.text((x + 34, y + 92), a2, font=F(BOLD, 36), fill=CREAM, anchor='ls')
        y += 132
    y += 10
    a = ease((t - 2.2) / 0.4); text_a(c, (72, y), 'DENEME', F(BOLD, 32), RED, a); y += 54
    deneme = ['Tonunu seçemediğin ürünlerle dolu kutu.',
              'Yarısı aksesuar olan takvim.']
    for j, it in enumerate(deneme):
        s = ease((t - 2.4 - j * 0.3) / 0.4)
        if s <= 0: continue
        x = 72 - int(40 * (1 - s))
        cross(d, x + 4, y + 8, 1.0, RED)
        text_a(c, (x + 54, y), it, F(MED, 30), PLUM, s)
        y += 50
    a = ease((t - 3.1) / 0.4)
    text_a(c, (72, y + 14), 'İpucu: bir arkadaşınla bölüş.', F(ACC, 36), BERRY, a)
    meter(c, t, 880, 1180, 0.62, back((t - 0.6) / 0.5))
    footer(c, 4, PLUM)
    logo(c, 'B'); return c


# ---------- 5 · SORU
def p5(t):
    c = Image.new('RGB', (W, H), RED); d = ImageDraw.Draw(c)
    blobs(c, t, BERRY, (W - 60, 1220), 380)
    sparkle(d, 950, 300, 30 + 6 * math.sin(t * 4), PINK)
    for txt, font, y, st, col in [('Sen hangi', F(BOLD, 96), 200, 0.2, CREAM),
                                  ('takımdasın?', F(ACC, 112), 306, 0.4, PINK)]:
        a = ease((t - st) / 0.5); text_a(c, (70, y), txt, font, col, a, int(30 * (1 - a)))
    opts = [('A', 'Her sabah bir kapı açarım'), ('B', 'Param tek tam boya gider'),
            ('C', 'Arkadaşla bölüşürüz'), ('D', 'Kendi takvimimi yaparım')]
    y = 480
    for k, (l, txt) in enumerate(opts):
        s = ease((t - 0.9 - k * 0.25) / 0.45)
        if s > 0:
            x = 70 - int(60 * (1 - s))
            d.rounded_rectangle([x, y, x + 660, y + 88], radius=44, fill=CREAM)
            d.ellipse([x + 10, y + 8, x + 86, y + 84], fill=PLUM)
            d.text((x + 48, y + 64), l, font=F(BOLD, 44), fill=CREAM, anchor='ms')
            d.text((x + 108, y + 61), txt, font=F(BOLD, 32), fill=PLUM, anchor='ls')
        y += 100
    sticker(c, (330, 940), 'Harfini yorumlara yaz ›', F(BOLD, 40), PLUM, CREAM, -3,
            back((t - 2.0) / 0.45) * (1 + 0.03 * math.sin(t * 6)), 34, 18)
    a = ease((t - 2.5) / 0.4)
    text_a(c, (72, 1030), 'Takvim meraklısı', F(BOLD, 40), CREAM, a)
    text_a(c, (72, 1080), 'arkadaşına gönder.', F(ACC, 52), PINK, a)
    advent(c, t, 880, 1090, 0.42, back((t - 0.8) / 0.5), PLUM)
    footer(c, 5, CREAM)
    logo(c, 'A'); return c


# ---------- STORY
def story(t):
    SW, SH = 1080, 1920
    c = Image.new('RGB', (SW, SH), PLUM); d = ImageDraw.Draw(c)
    p = math.sin(t * 1.5) * 22; r = int(460 * ease(t / 0.8))
    d.ellipse([1080 - r - p, 1420 - r - p, 1080 + r + p, 1420 + r + p], fill=BERRY)
    dots(d, 820, 430, 5, 3, 44, 6, (78, 44, 62))
    sticker(c, (300, 420), 'PUDRA GÜNDEM', F(BOLD, 34), PINK, PLUM, -5, back((t - 0.1) / 0.4))
    for txt, font, y, st, col in [('Advent takvimi', F(BOLD, 100), 500, 0.3, CREAM),
                                  ('almadan önce', F(BOLD, 100), 612, 0.5, CREAM),
                                  ('bu hesabı yap.', F(ACC, 84), 734, 0.75, PINK),
                                  ('Kutudaki “değer” her zaman doğru değil.', F(MED, 38), 860, 1.1, CREAM)]:
        a = ease((t - st) / 0.5); text_a(c, (70, y), txt, font, col, a, int(30 * (1 - a)))
    advent(c, t, SW // 2, 1250, 0.62, 1.0, RED)
    s2 = back((t - 2.2) / 0.45)
    if s2 > 0: sticker(c, (SW // 2 + int(8 * math.sin(t * 6)), 1580), 'Test yeni gönderide ›', F(BOLD, 44), RED, CREAM, -2, s2, 42, 22)
    logo(c, 'A', True); return c


PAGES = [p1_cover, p2, p3, p4, p5]
if __name__ == '__main__':
    arg = sys.argv[1]
    if arg == 'preview':
        tt = float(sys.argv[2]) if len(sys.argv) > 2 else 5
        fr = [f(tt) for f in PAGES]
        s = Image.new('RGB', (3 * 550 + 10, 2 * 685 + 10), (230, 230, 230))
        for k, im in enumerate(fr): s.paste(im.resize((540, 675)), ((k % 3) * 550 + 10, (k // 3) * 685 + 10))
        s.paste(story(tt).resize((380, 675)), (2 * 550 + 90, 685 + 10))
        s.save(f'{OUT}/sheet.jpg', quality=85)
    elif arg == 'story':
        render(story, f'{OUT}/story.mp4', 6, (1080, 1920), f'{OUT}/story.jpg')
    else:
        i = int(arg); render(PAGES[i - 1], f'{OUT}/p{i}.mp4', 6, (W, H), f'{OUT}/p{i}.jpg')
