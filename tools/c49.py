"""49. hafta (30 Kasım – 6 Aralık 2026) carousel'leri:
KIRMIZI BAYRAK mesajlaşma (30 Kas), KANDIRILMAMAK İÇİN kuaför (2 Ara), YAŞ KÖŞESİ kış stili (4 Ara)."""
from c47 import *
from c48 import BLACK, GOLD, ORANGE, heart
import sys, os
CAMEL = (196, 150, 104); CAMEL2 = (160, 116, 76); GREY2 = (150, 140, 150)


# ================== ILLÜSTRASYONLAR — mesajlaşma
def phone_body(d, x, cy, body=PLUM, scr=CREAM, w=170, h=320):
    d.rounded_rectangle([x - w / 2, cy - h / 2, x + w / 2, cy + h / 2], radius=34, fill=body)
    d.rounded_rectangle([x - w / 2 + 14, cy - h / 2 + 30, x + w / 2 - 14, cy + h / 2 - 30], radius=16, fill=scr)


def ill_midnight(c, t, cx, cy, bg):
    d = ImageDraw.Draw(c)
    mx, my = cx + 250, cy - 120; k = back(t / 0.5); r = 110 * k
    if r > 1:
        d.ellipse([mx - r, my - r, mx + r, my + r], fill=GOLD)
        d.ellipse([mx - r + 55 * k, my - r - 25 * k, mx + r + 55 * k, my + r - 25 * k], fill=bg)
    for j, (sx, sy) in enumerate([(cx + 80, cy - 200), (cx + 420, cy + 20), (cx - 380, cy - 180)]):
        sparkle(d, sx, sy, 20 * (1 + 0.3 * math.sin(t * 4 + j)), CREAM)
    x = cx - 180
    phone_body(d, x, cy + 20, PINK, CREAM)
    n = min(12, int(1 + 11 * ease((t - 0.3) / 1.2)))
    d.text((x, cy - 70), f'01:{n:02d}', font=F(BOLD, 40), fill=PLUM, anchor='mm')
    sh = math.sin(t * 40) * 6 if 1.0 < (t % 2.0) < 1.4 else 0
    bubble(c, cx + 150 + sh, cy + 90, 'uyudun mu?', F(BOLD, 38), RED, CREAM, back((t - 0.9) / 0.4), -3)


def ill_haha(c, t, cx, cy):
    bubble(c, cx - 120, cy - 130, 'Bunu konuşmamız lazım.', F(BOLD, 34), PLUM, CREAM, back((t - 0.2) / 0.4), -2)
    k = back((t - 1.0) / 0.4)
    if k > 0:
        bubble(c, cx + 200, cy + 10, 'HAHAHAHA', F(BOLD, 44), GOLD, PLUM, k * (1 + 0.06 * math.sin(t * 9)), 4, 'right')
    k = back((t - 1.7) / 0.4)
    if k > 0:
        bubble(c, cx + 150, cy + 150, 'boş ver yaa', F(MED, 30), CREAM, PLUM, k, -2, 'right')


def ill_seen(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    x = cx - 230
    phone_body(d, x, cy, PLUM, CREAM)
    bubble(c, x + 10, cy - 70, 'Nasılsın?', F(BOLD, 26), RED, CREAM, back((t - 0.2) / 0.4), 0)
    k = ease((t - 0.7) / 0.3)
    if k > 0:
        col = (60, 140, 220)
        for dx in (0, 18):
            d.line([(x + 10 + dx, cy + 10), (x + 22 + dx, cy + 24), (x + 46 + dx, cy - 4)], fill=col, width=6)
        d.text((x, cy + 70), 'Görüldü', font=F(MED, 26), fill=GREY2, anchor='mm')
    # story halkaları patlıyor
    cols = [RED, ORANGE, PINK, BERRY]
    for j in range(4):
        kk = back((t - 1.0 - j * 0.25) / 0.4)
        if kk <= 0: continue
        sx = cx + 70 + (j % 2) * 190; sy = cy - 110 + (j // 2) * 200 + 8 * math.sin(t * 3 + j)
        r = 72 * kk
        d.ellipse([sx - r, sy - r, sx + r, sy + r], outline=cols[j], width=10)
        if r > 18: d.ellipse([sx - r + 16, sy - r + 16, sx + r - 16, sy + r - 16], fill=CREAM)
        d.ellipse([sx - 20 * kk, sy - 30 * kk, sx + 20 * kk, sy + 10 * kk], fill=PLUM)
        d.chord([sx - 36 * kk, sy + 10 * kk, sx + 36 * kk, sy + 60 * kk], 180, 360, fill=PLUM)


def ill_calendar(c, t, cx, cy, fg=PLUM):
    d = ImageDraw.Draw(c)
    x0, y0, w, h = cx - 330, cy - 170, 400, 360
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=28, fill=CREAM)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 80], radius=28, fill=RED)
    d.rectangle([x0, y0 + 50, x0 + w, y0 + 80], fill=RED)
    for xx in (x0 + 100, x0 + 300): d.rounded_rectangle([xx - 10, y0 - 26, xx + 10, y0 + 30], radius=8, fill=fg)
    for j in range(12):
        gx = x0 + 50 + (j % 4) * 100; gy = y0 + 130 + (j // 4) * 80
        d.rounded_rectangle([gx - 26, gy - 22, gx + 26, gy + 22], radius=8, fill=(238, 226, 230))
        k = ease((t - 0.5 - j * 0.12) / 0.25)
        if k > 0 and j in (1, 4, 6, 9, 11):
            L = 22 * k
            d.line([(gx - L, gy - L), (gx + L, gy + L)], fill=RED, width=7)
            d.line([(gx - L, gy + L), (gx + L, gy - L)], fill=RED, width=7)
    bubble(c, cx + 230, cy - 80, 'bakarız...', F(BOLD, 40), PLUM, CREAM, back((t - 1.0) / 0.4), 4, 'right')
    k = back((t - 1.6) / 0.4)
    if k > 0: d.text((cx + 260, cy + 120), '?', font=F(BOLD, int(150 * k) + 1), fill=RED, anchor='mm')


def ill_shrink(c, t, cx, cy, fg=CREAM):
    d = ImageDraw.Draw(c)
    bubble(c, cx - 150, cy - 160, 'Sen çok alınıyorsun.', F(BOLD, 34), fg, RED, back((t - 0.2) / 0.4), -3)
    s = 1 - 0.45 * ease((t - 0.9) / 1.4)
    hx, hy = cx + 230, cy + 40
    heart(d, hx, hy, 110 * s * (1 + 0.04 * math.sin(t * 6)), PINK)
    k = back((t - 2.0) / 0.4)
    if k > 0: sticker(c, (cx - 170, cy + 120), 'Abartmıyorsun.', F(BOLD, 34), PLUM, CREAM, -4, k, 26, 12)


# ================== A · KIRMIZI BAYRAK (30 Kasım)
def a_cover(t):
    c = Image.new('RGB', (W, H), RED); d = ImageDraw.Draw(c)
    blobs(c, t, PLUM, (W - 60, 1180), 420)
    r2 = int(220 * ease(t / 0.8)); d.ellipse([-120 - r2, 260 - r2, -120 + r2, 260 + r2], fill=(232, 80, 96))
    waving_flag(d, 700, 760, 420, t, CREAM, PLUM)
    sticker(c, (W - 260, 110), 'KIRMIZI BAYRAK', F(BOLD, 30), CREAM, RED, 5, back((t - 0.1) / 0.4))
    for txt, font, y, st, col in [('Mesajlaşmada', F(BOLD, 98), 220, 0.2, CREAM), ('5 kırmızı', F(ACC, 124), 335, 0.4, PLUM), ('bayrak.', F(BOLD, 98), 480, 0.6, CREAM)]:
        a = ease((t - st) / 0.5); text_a(c, (66, y), txt, font, col, a, int(30 * (1 - a)))
    a = ease((t - 1.2) / 0.5)
    text_a(c, (70, 650), 'Telefonun her şeyi anlatıyor.', F(MED, 40), CREAM, a)
    text_a(c, (70, 702), 'Biri bile tanıdıksa, sonuna kadar kaydır.', F(MED, 40), CREAM, a)
    bubble(c, 330, 880, 'uyudun mu?', F(BOLD, 40), CREAM, RED, back((t - 1.4) / 0.4), -5)
    s = back((t - 1.8) / 0.4)
    if s > 0: sticker(c, (200, 1040), 'Kaydet', F(BOLD, 42), PLUM, CREAM, -6, s, 34, 14)
    text_a(c, (70 + int(8 * math.sin(t * 6)), 1230), 'kaydır  ›', F(BOLD, 38), CREAM, ease((t - 2.0) / 0.4))
    logo(c, 'A'); return c

def a_cover0(t): return a_cover(t + 3.5)

STK_A = 'KIRMIZI BAYRAK'
def a1(t): return item_page(t, 2, 6, PLUM, BERRY, CREAM, PINK, STK_A, (RED, CREAM), '01', ['Sadece gece', 'yarısı yazar.'],
                            'Gün boyu ortada yok, saat 01.00\'de "uyudun mu?" Bu ilgi değil; senin günün değil, onun boşluğu önemli.',
                            lambda c, t, y: ill_midnight(c, t, 540, 1010, PLUM), 'B')
def a2(t): return item_page(t, 3, 6, PINK, (236, 170, 192), PLUM, RED, STK_A, (RED, CREAM), '02', ['Ciddi konuyu', 'şakaya vurur.'],
                            'Önemli bir şey yazdın, cevap bir kahkaha. Konuşmak istemediğini her seferinde böyle söylüyor.',
                            lambda c, t, y: ill_haha(c, t, 520, 1010), 'B')
def a3(t): return item_page(t, 4, 6, CREAM, PINK, PLUM, BERRY, STK_A, (RED, CREAM), '03', ['Görüldü bırakır,', 'story atar.'],
                            'Mesajın iki gündür cevapsız ama hikâyeleri hiç durmuyor. Meşgul değil; öncelik listesinde değilsin.',
                            lambda c, t, y: ill_seen(c, t, 560, 1020), 'B')
def a4(t): return item_page(t, 5, 6, BERRY, (120, 12, 60), CREAM, PINK, STK_A, (CREAM, BERRY), '04', ['Plan hep', '"bakarız".'],
                            'Somut gün yok, saat yok, son dakika iptali alışkanlık. Seni yedek plan gibi bekletiyor.',
                            lambda c, t, y: ill_calendar(c, t, 560, 1010), 'A')
def a5(t): return item_page(t, 6, 6, RED, BERRY, CREAM, PLUM, STK_A, (CREAM, RED), '05', ['"Çok alınıyorsun"', 'der.'],
                            'Kırıldığını söyleyince konu birden senin hassaslığın olur. Duyguların abartı değil.',
                            lambda c, t, y: ill_shrink(c, t, 520, 880), 'A', 'Kaçı tanıdık? Sayıyı yaz ›')


# ================== ILLÜSTRASYONLAR — kuaför
def scissors(d, cx, cy, s, ang, col=PLUM, ring=RED):
    for sgn in (-1, 1):
        a = ang + sgn * 0.25
        x2, y2 = cx + 220 * s * math.cos(a), cy + 220 * s * math.sin(a)
        d.line([(cx, cy), (x2, y2)], fill=col, width=int(18 * s) + 1)
        bx, by = cx - 90 * s * math.cos(a - sgn * 0.5), cy - 90 * s * math.sin(a - sgn * 0.5)
        d.line([(cx, cy), (bx, by)], fill=col, width=int(14 * s) + 1)
        d.ellipse([bx - 42 * s, by - 42 * s, bx + 42 * s, by + 42 * s], outline=ring, width=int(14 * s) + 1)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=CREAM)


def ill_price(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    sw = math.sin(t * 2.2) * 8
    tag = Image.new('RGBA', (420, 260), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
    td.polygon([(0, 130), (80, 15), (410, 15), (410, 245), (80, 245)], fill=CREAM)
    td.ellipse([50, 112, 86, 148], fill=PINK)
    td.text((250, 130), '? TL', font=F(BOLD, 96), fill=RED, anchor='mm')
    k = back((t - 0.1) / 0.5)
    if k > 0:
        tg = tag.resize((max(1, int(420 * k)), max(1, int(260 * k)))).rotate(-10 + sw, expand=True, resample=Image.BICUBIC)
        c.paste(tg, (int(cx - 140 - tg.width / 2), int(cy - tg.height / 2)), tg)
    scissors(d, cx + 250, cy + 40, 0.8, -1.2 + 0.15 * math.sin(t * 5))
    items = ['boya', 'bakım', 'fön']
    for j, it in enumerate(items):
        kk = back((t - 1.0 - j * 0.25) / 0.4)
        sticker(c, (cx - 330 + j * 190, cy + 220), '+ ' + it, F(BOLD, 30), PLUM, CREAM, (-1) ** j * 4, kk, 22, 10)


def ill_swatch(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    tones = [(250, 226, 160), (226, 186, 110), (196, 140, 70), (150, 96, 50)]
    for j, col in enumerate(tones):
        k = back((t - 0.2 - j * 0.2) / 0.4)
        if k <= 0: continue
        x = cx - 330 + j * 170; y = cy - 40 + 10 * math.sin(t * 2 + j)
        d.rounded_rectangle([x - 70 * k, y - 120 * k, x + 70 * k, y + 120 * k], radius=24, fill=CREAM)
        d.rounded_rectangle([x - 56 * k, y - 106 * k, x + 56 * k, y + 70 * k], radius=16, fill=col)
        for w in range(3):
            d.arc([x - 40 * k, y - 90 * k + w * 50 * k, x + 40 * k, y - 30 * k + w * 50 * k], 200, 340, fill=CREAM, width=5)
    text_a(c, (cx - 330, cy + 150), '"bal sarısı" ?', F(BOLD, 34), PLUM, ease((t - 1.0) / 0.4))
    sel = int((t * 1.2) % 4)
    k = ease((t - 1.4) / 0.4)
    if k > 0:
        x = cx - 330 + 1 * 170
        d.rounded_rectangle([x - 80, cy - 170, x + 80, cy + 90], radius=28, outline=RED, width=10)
        sticker(c, (x + 60, cy - 180), 'BU!', F(BOLD, 34), RED, CREAM, 8, k, 22, 10)


def ill_extra(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    from c48 import jar
    jar(d, cx - 220, cy + 10, 'MASKE', BERRY, 1.0 + 0.03 * math.sin(t * 3))
    bubble(c, cx + 150, cy - 140, 'Bakım da yapalım mı?', F(BOLD, 32), PLUM, CREAM, back((t - 0.4) / 0.4), 3, 'right')
    k = back((t - 1.2) / 0.4)
    if k > 0: sticker(c, (cx + 200, cy + 30), 'Ücreti ne kadar?', F(BOLD, 36), RED, CREAM, -4, k, 28, 14)
    sparks_c(d, t, [(cx - 80, cy - 150, 24), (cx - 360, cy - 40, 18)], PINK)


def sparks_c(d, t, pts, col):
    for j, (x, y, r) in enumerate(pts):
        sparkle(d, x, y, r * (1 + 0.3 * math.sin(t * 4 + j)), col)


def ill_steps(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    cols = [(70, 40, 30), (130, 80, 46), (196, 140, 80), (238, 210, 150)]
    labs = ['ŞİMDİ', '1. SEANS', '2. SEANS', 'HEDEF']
    for j, col in enumerate(cols):
        k = back((t - 0.2 - j * 0.35) / 0.4)
        if k <= 0: continue
        x = cx - 330 + j * 220; y = cy + 40 - j * 50
        r = 78 * k
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        text_a(c, (x, y + 120), labs[j], F(BOLD, 26), CREAM, min(1, k), anchor='ms')
        if j < 3:
            d.line([(x + 90, y - 10), (x + 128, y - 30)], fill=PINK, width=8)
    k = back((t - 1.8) / 0.4)
    if k > 0: sticker(c, (cx - 220, cy - 160), 'Acele = kırılma', F(BOLD, 32), RED, CREAM, -4, k, 26, 12)


def ill_ruler(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    x0 = cx - 360; y = cy + 60
    d.rounded_rectangle([x0, y - 40, x0 + 640, y + 40], radius=10, fill=GOLD)
    for i in range(17):
        x = x0 + 20 + i * 37.5; L = 34 if i % 2 == 0 else 18
        d.line([(x, y - 40), (x, y - 40 + L)], fill=PLUM, width=4)
        if i % 4 == 0: d.text((x, y + 16), str(i // 2), font=F(BOLD, 22), fill=PLUM, anchor='mm')
    p = ease((t - 0.5) / 1.2)
    sx = x0 + 20 + 37.5 * 6 * p
    scissors(d, sx, y - 150, 0.7, 1.57 + 0.18 * math.sin(t * 8))
    k = back((t - 1.8) / 0.4)
    if k > 0: sticker(c, (cx + 160, cy - 160), 'Sadece 3 cm!', F(BOLD, 36), PLUM, CREAM, 4, k, 28, 14)


# ================== B · KANDIRILMAMAK İÇİN — kuaför (2 Aralık)
def b_cover(t):
    c = Image.new('RGB', (W, H), PLUM); d = ImageDraw.Draw(c)
    blobs(c, t, BERRY, (W - 80, 1120), 420)
    dots(d, 800, 470, 5, 3, 44, 6, (90, 50, 70))
    sticker(c, (W - 300, 110), 'KANDIRILMAMAK İÇİN', F(BOLD, 28), PINK, PLUM, 5, back((t - 0.1) / 0.4))
    for txt, font, y, st, col in [('Kuaförde', F(BOLD, 104), 210, 0.2, CREAM), ('kandırılmamak', F(ACC, 120), 322, 0.35, PINK), ('için 5 kural.', F(BOLD, 104), 470, 0.55, CREAM)]:
        a = ease((t - st) / 0.5); text_a(c, (66, y), txt, font, col, a, int(30 * (1 - a)))
    a = ease((t - 1.2) / 0.5)
    text_a(c, (70, 650), 'Hem saçını hem cüzdanını korur.', F(MED, 40), CREAM, a)
    text_a(c, (70, 702), 'Randevudan önce kaydet.', F(MED, 40), CREAM, a)
    scissors(d, 760, 960, 1.15, -0.9 + 0.2 * math.sin(t * 4), CREAM, PINK)
    for j in range(8):
        p = ((t * 0.4 + j * 0.125) % 1.0)
        x = 560 + (j * 67) % 380; y = 1000 + p * 200
        d.arc([x - 30, y - 30, x + 30, y + 30], 200, 320, fill=GOLD, width=6)
    s = back((t - 1.8) / 0.4)
    if s > 0: sticker(c, (220, 900), 'Kaydet', F(BOLD, 42), RED, CREAM, -6, s, 34, 14)
    text_a(c, (70 + int(8 * math.sin(t * 6)), 1230), 'kaydır  ›', F(BOLD, 38), CREAM, ease((t - 2.0) / 0.4))
    logo(c, 'B'); return c

def b_cover0(t): return b_cover(t + 3.5)

STK_B = 'KANDIRILMAMAK İÇİN'
def b1(t): return item_page(t, 2, 6, PINK, (236, 170, 192), PLUM, BERRY, STK_B, (PLUM, CREAM), '01', ['Fiyatı koltuğa', 'oturmadan sor.'],
                            'Boya, bakım, fön ayrı mı? Saç uzunluğuna göre fark var mı? Toplam tutarı işlem başlamadan netleştir.',
                            lambda c, t, y: ill_price(c, t, 540, 1000), 'B')
def b2(t): return item_page(t, 3, 6, CREAM, PINK, PLUM, RED, STK_B, (PLUM, CREAM), '02', ['Rengi fotoğrafla', 'anlat.'],
                            '"Bal sarısı" herkesin aklında başka bir ton. İstediğin ve istemediğin rengin fotoğrafını göster.',
                            lambda c, t, y: ill_swatch(c, t, 560, 1010), 'B')
def b3(t): return item_page(t, 4, 6, PLUM, BERRY, CREAM, PINK, STK_B, (PINK, PLUM), '03', ['Ekstraya "evet"', 'demeden sor.'],
                            '"Bir de bakım yapalım mı?" Ücretliyse hesapta sürpriz olur. Her eklemenin fiyatını önceden öğren.',
                            lambda c, t, y: ill_extra(c, t, 560, 1020), 'B')
def b4(t): return item_page(t, 5, 6, BERRY, (120, 12, 60), CREAM, PINK, STK_B, (PINK, PLUM), '04', ['Koyudan sarıya', 'tek seans değil.'],
                            'Koyu boyalı saç çoğu zaman tek seansta açılmaz; zorlamak kırılma demek. İyi kuaför süreci seanslara böler.',
                            lambda c, t, y: ill_steps(c, t, 560, 990), 'A')
def b5(t): return item_page(t, 6, 6, CREAM, PINK, PLUM, BERRY, STK_B, (PLUM, CREAM), '05', ['"Uçlarını al"', 'yetmez.'],
                            'Kaç santim? Parmaklarınla göster. Makas değmeden önce uzunluğu aynada birlikte belirleyin.',
                            lambda c, t, y: ill_ruler(c, t, 560, 880), 'B', 'Kuaföre giden arkadaşına gönder ›')


# ================== ILLÜSTRASYONLAR — yaş köşesi kış stili
def coat(c, t, cx, cy, col, lap, s=1.0, belt=None):
    lay = Image.new('RGBA', (440, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon([(120, 20), (40, 80), (0, 470), (70, 480), (110, 210)], fill=col)
    d.polygon([(320, 20), (400, 80), (440, 470), (370, 480), (330, 210)], fill=col)
    d.polygon([(100, 20), (340, 20), (380, 630), (60, 630)], fill=col)
    d.polygon([(170, 20), (220, 240), (270, 20)], fill=CREAM)
    d.polygon([(150, 20), (220, 270), (185, 140), (120, 130)], fill=lap)
    d.polygon([(290, 20), (220, 270), (255, 140), (320, 130)], fill=lap)
    if belt: d.rectangle([75, 360, 365, 392], fill=belt)
    for y in (300, 430, 520): d.ellipse([235, y, 257, y + 22], fill=lap)
    lay = lay.rotate(math.sin(t * 2) * 3, expand=True, resample=Image.BICUBIC)
    if s != 1: lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.LANCZOS)
    c.paste(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)), lay)


def ill_coat(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    coat(c, t, cx - 170, cy + 30, CAMEL, CAMEL2, 0.75, CAMEL2)
    k = back((t - 0.8) / 0.4)
    if k > 0: sticker(c, (cx + 220, cy - 120), 'Omuz otursun', F(BOLD, 32), PLUM, CREAM, 4, k, 26, 12)
    k = back((t - 1.3) / 0.4)
    if k > 0: sticker(c, (cx + 230, cy + 10), 'Sade kesim', F(BOLD, 32), RED, CREAM, -3, k, 26, 12)
    k = back((t - 1.8) / 0.4)
    if k > 0: sticker(c, (cx + 210, cy + 140), '10 kış giyilir', F(BOLD, 32), BERRY, CREAM, 3, k, 26, 12)


def ill_tonal(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    tones = [(246, 236, 222), (226, 208, 186), (200, 176, 150), (168, 140, 112)]
    x = cx - 200
    shapes = [(x - 110, cy - 220, x + 110, cy - 60), (x - 120, cy - 60, x + 120, cy + 140), (x - 100, cy + 140, x + 100, cy + 200)]
    for j, (a0, b0, a1_, b1_) in enumerate(shapes):
        k = ease((t - 0.2 - j * 0.3) / 0.4)
        if k <= 0: continue
        off = int((1 - k) * 80)
        d.rounded_rectangle([a0 - off, b0, a1_ - off, b1_], radius=30, fill=tones[j])
    d.ellipse([x - 60, cy - 330, x + 60, cy - 210], fill=tones[0])
    for j, col in enumerate(tones):
        k = back((t - 1.0 - j * 0.2) / 0.4)
        if k <= 0: continue
        sx = cx + 170 + (j % 2) * 140; sy = cy - 120 + (j // 2) * 160; r = 60 * k
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=col)
    k = back((t - 1.9) / 0.4)
    if k > 0: sticker(c, (cx + 240, cy + 210), 'Ton sür ton', F(BOLD, 34), PLUM, CREAM, -4, k, 26, 12)


def ill_face_scarf(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    hx, hy = cx - 160, cy - 120
    glow = ease((t - 1.0) / 0.8)
    if glow > 0:
        r = 150 + 30 * glow + 6 * math.sin(t * 4)
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=(255, 230, 200))
    d.ellipse([hx - 100, hy - 120, hx + 100, hy + 110], fill=(236, 196, 166))
    d.chord([hx - 120, hy - 150, hx + 120, hy + 40], 180, 360, fill=PLUM)
    for ex in (-38, 38): d.ellipse([hx + ex - 10, hy - 10, hx + ex + 10, hy + 10], fill=PLUM)
    d.arc([hx - 34, hy + 30, hx + 34, hy + 70], 20, 160, fill=RED, width=7)
    d.rounded_rectangle([hx - 150, hy + 110, hx + 150, hy + 300], radius=40, fill=BLACK)
    k = ease((t - 0.6) / 0.6)
    if k > 0:
        d.rounded_rectangle([hx - 130, hy + 100, hx - 130 + 260 * k, hy + 170], radius=34, fill=BERRY)
        if k > 0.9:
            d.polygon([(hx + 60, hy + 150), (hx + 110, hy + 150), (hx + 120, hy + 290), (hx + 70, hy + 280)], fill=BERRY)
    for j, (sx, sy) in enumerate([(hx + 180, hy - 120), (hx - 190, hy - 40)]):
        if glow > 0: sparkle(d, sx, sy, 26 * glow * (1 + 0.2 * math.sin(t * 5 + j)), GOLD)
    k = back((t - 1.6) / 0.4)
    if k > 0: sticker(c, (cx + 250, cy - 60), 'Yüz aydınlanır', F(BOLD, 32), RED, CREAM, 4, k, 26, 12)


def ill_redcoat(c, t, cx, cy):
    d = ImageDraw.Draw(c)
    coat(c, t, cx - 170, cy + 30, RED, (170, 20, 40), 0.72)
    for j, (sx, sy, r) in enumerate([(cx + 120, cy - 220, 34), (cx + 330, cy - 60, 24), (cx + 140, cy + 160, 20), (cx - 380, cy - 180, 22)]):
        sparkle(d, sx, sy, r * (1 + 0.35 * math.sin(t * 4 + j)), GOLD)
    k = back((t - 1.0) / 0.4)
    if k > 0: sticker(c, (cx + 240, cy + 40), 'Renk sen ol', F(BOLD, 36), PLUM, CREAM, -4, k, 28, 14)


# ================== C · YAŞ KÖŞESİ kış stili (4 Aralık)
def c_cover(t):
    c = Image.new('RGB', (W, H), BERRY); d = ImageDraw.Draw(c)
    blobs(c, t, (120, 12, 60), (W - 60, 1150), 420)
    sticker(c, (W - 230, 110), 'YAŞ KÖŞESİ', F(BOLD, 30), PINK, PLUM, 5, back((t - 0.1) / 0.4))
    for txt, font, y, st, col in [('Yaşına göre', F(BOLD, 100), 210, 0.2, CREAM), ('kış stilinde', F(ACC, 120), 322, 0.4, PINK), ('tek kural.', F(BOLD, 100), 470, 0.6, CREAM)]:
        a = ease((t - st) / 0.5); text_a(c, (66, y), txt, font, col, a, int(30 * (1 - a)))
    a = ease((t - 1.2) / 0.5)
    text_a(c, (70, 650), 'Dört yaş, dört kural. Seninki hangisi?', F(MED, 40), CREAM, a)
    for j in range(14):
        p = ((t * 0.25 + j * 0.071) % 1.0)
        x = 80 + (j * 137) % 920; y = 760 + p * 440
        sparkle(d, x, y, 8 + (j % 3) * 4, CREAM)
    cols = [PINK, RED, CREAM, GOLD]
    for j, lab in enumerate(["20'ler", "30'lar", "40'lar", '50+']):
        k = back((t - 0.6 - j * 0.25) / 0.4)
        if k <= 0: continue
        x = 180 + j * 240; y = 900 + int(14 * math.sin(t * 3 + j)); r = 105 * k
        d.ellipse([x - r, y - r, x + r, y + r], fill=cols[j])
        text_a(c, (x, y + 18 * k), lab, F(BOLD, max(6, int(48 * k))), PLUM, 1, anchor='ms')
    s = back((t - 1.8) / 0.4)
    if s > 0: sticker(c, (210, 1110), 'Kaydet', F(BOLD, 42), RED, CREAM, -6, s, 34, 14)
    text_a(c, (70 + int(8 * math.sin(t * 6)), 1235), 'kaydır  ›', F(BOLD, 38), CREAM, ease((t - 2.0) / 0.4))
    logo(c, 'A'); return c

def c_cover0(t): return c_cover(t + 3.5)

STK_C = 'YAŞ KÖŞESİ'
def c1(t): return item_page(t, 2, 6, PINK, (236, 170, 192), PLUM, BERRY, STK_C, (BERRY, CREAM), "20'LER", ['Trend değil,', 'kesim al.'],
                            'Bu kış tek kaban alacaksan omzu oturan, sade kesimi seç. Trend mont bir sezon gider, iyi kaban yıllarca.',
                            lambda c, t, y: ill_coat(c, t, 540, 1010), 'B')
def c2(t): return item_page(t, 3, 6, CREAM, PINK, PLUM, RED, STK_C, (BERRY, CREAM), "30'LAR", ['Tepeden tırnağa', 'tek renk.'],
                            'Krem, deve tüyü ya da gri: ton sür ton giyin. Boyu uzun gösterir, sade parçaları bile pahalı gösterir.',
                            lambda c, t, y: ill_tonal(c, t, 540, 1030), 'B')
def c3(t): return item_page(t, 4, 6, PLUM, BERRY, CREAM, PINK, STK_C, (PINK, PLUM), "40'LAR", ['Yüzüne yakın', 'renk.'],
                            'Siyah boğazlı kazak yüzü yorgun gösterebilir. Yakaya bordo, krem ya da pudra bir atkı ekle.',
                            lambda c, t, y: ill_face_scarf(c, t, 540, 1010), 'B')
def c4(t): return item_page(t, 5, 6, CREAM, PINK, PLUM, RED, STK_C, (BERRY, CREAM), '50+', ['Kural yok:', 'kırmızı giy.'],
                            'Kırmızı kaban, rugan çizme, iri küpe. Kışın grisinde renk sen ol; kimseden izin alma.',
                            lambda c, t, y: ill_redcoat(c, t, 540, 1010), 'B')

def c5(t):
    c = Image.new('RGB', (W, H), RED); d = ImageDraw.Draw(c)
    blobs(c, t, PLUM, (W - 60, 1220), 380)
    sparkle(d, 930, 300, 30 + 6 * math.sin(t * 4), PINK)
    for txt, font, y, st, col in [('Sen hangi kuralı', F(BOLD, 88), 200, 0.2, CREAM), ('uyguluyorsun?', F(ACC, 112), 305, 0.4, PINK)]:
        a = ease((t - st) / 0.5); text_a(c, (70, y), txt, font, col, a, int(30 * (1 - a)))
    opts = [('A', 'İyi kesim kaban'), ('B', 'Tepeden tırnağa tek renk'), ('C', 'Yüze yakın renk'), ('D', 'Kural yok, kırmızı')]
    y = 500
    for k, (l, txt) in enumerate(opts):
        s = ease((t - 0.8 - k * 0.25) / 0.45)
        if s > 0:
            x = 70 - int(60 * (1 - s))
            d.rounded_rectangle([x, y, x + 720, y + 96], radius=48, fill=CREAM)
            d.ellipse([x + 10, y + 8, x + 90, y + 88], fill=PLUM)
            d.text((x + 50, y + 66), l, font=F(BOLD, 46), fill=CREAM, anchor='ms')
            d.text((x + 116, y + 66), txt, font=F(BOLD, 40), fill=PLUM, anchor='ls')
        y += 112
    sticker(c, (360, 1010), 'Harfini yorumlara yaz ›', F(BOLD, 42), PLUM, CREAM, -3, back((t - 2.0) / 0.45) * (1 + 0.03 * math.sin(t * 6)), 36, 18)
    a = ease((t - 2.5) / 0.4)
    text_a(c, (72, 1105), 'Annene, kızına, arkadaşına', F(BOLD, 40), CREAM, a)
    text_a(c, (72, 1157), 'gönder.', F(ACC, 52), PINK, a)
    footer(c, 6, 6, CREAM)
    logo(c, 'A'); return c


SETS = {
    'a': ('1130_kirmizibayrak_mesaj', [a_cover0, a1, a2, a3, a4, a5], '2026-11'),
    'b': ('1202_kuafor', [b_cover0, b1, b2, b3, b4, b5], '2026-12'),
    'c': ('1204_yaskosesi_kis', [c_cover0, c1, c2, c3, c4, c5], '2026-12'),
}
if __name__ == '__main__':
    arg = sys.argv[1]
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
    if arg == 'preview':
        tt = float(sys.argv[2]); key = sys.argv[3]
        pages = SETS[key][1]
        s = Image.new('RGB', (3 * 550 + 10, 2 * 685 + 10), (230, 230, 230))
        for k, f in enumerate(pages): s.paste(f(tt).resize((540, 675)), ((k % 3) * 550 + 10, (k // 3) * 685 + 10))
        s.save(sys.argv[4], quality=85)
    else:
        key, i = arg[0], int(arg[1:])
        name, pages, fold = SETS[key]
        os.makedirs(f'{root}/{fold}', exist_ok=True)
        render(pages[i - 1], f'{root}/{fold}/{name}_{i}.mp4', 6, (W, H))
        print('ok', arg, flush=True)
