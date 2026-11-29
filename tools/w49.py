"""49. hafta (30 Kasım – 6 Aralık 2026) story'leri."""
import os, sys, math
from w48 import *  # w46/w47 yardımcıları + edstil, note_story, BLACK, GOLD
import c47
from c49 import scissors, phone_body
from illus import bubble, heart_pts
from PIL import ImageFilter


def hrt(d, x, y, s, col): d.polygon(heart_pts(x, y, s), fill=col)


# ---------- Pazartesi 30 Kasım
def a1(t):  # 10:30 → Kırmızı bayrak carousel
    def ill(c, d, t):
        waving_flag(d, 760, 330, 320, t, RED, CREAM)
        k = back((t - 0.1) / 0.5)
        if k > 0.25:
            phone_body(d, 560, 540, PINK, CREAM, 200 * k, 380 * k)
            d.text((560, 470), '01:12', font=F(BOLD, max(8, int(44 * k))), fill=PLUM, anchor='mm')
        bubble(c, 700, 690, 'uyudun mu?', F(BOLD, 40), RED, CREAM, back((t - 0.8) / 0.4), -4)
    return promo(t, PLUM, BERRY, 'KIRMIZI BAYRAK', (RED, CREAM),
                 [('Mesajlaşmada', F(BOLD, 104), CREAM), ('5 kırmızı', F(ACC, 120), PINK), ('bayrak.', F(BOLD, 104), CREAM)],
                 ['Kaçı tanıdık? Say bakalım.'], 'Yeni gönderi profilde ›', ill, 'B', (CREAM, PLUM))

def a2(t):  # 13:00 topuk düellosu
    return duel(t, CREAM, BERRY, 'TOPUK DÜELLOSU', 'Kovboy ruhu: hangisi?', 'ayakkabi/IMG_4220.jpg', 'ayakkabi/IMG_4221.jpg',
                'İnek desenli', 'İşlemeli deri', cen=((0.5, 0.6), (0.5, 0.6)))

def a3(t):  # 19:00 ilişki — Hayır tam bir cümledir
    def ill(c, d, t):
        k = back((t - 0.1) / 0.5)
        bubble(c, 720, 470, 'HAYIR.', F(BOLD, 130), CREAM, RED, k, -5)
        k2 = back((t - 1.0) / 0.4)
        if k2 > 0: sticker(c, (840, 690), 'nokta.', F(ACC, 56), PLUM, CREAM, 6, k2, 30, 10)
        sparks(d, t, [(430, 360, 30, 0.6), (980, 330, 22, 0.9)], CREAM)
    return note_story(t, RED, (232, 80, 96), 'PAZARTESİ NOTU', (CREAM, RED),
                      [('"Hayır"', F(BOLD, 120)), ('tam bir cümledir.', F(ACC, 100))],
                      ['Açıklama borçlu değilsin.', 'Kibar ama net: "Hayır, olmaz."', 'Yeter.'],
                      'Buna ihtiyacı olana gönder ›', ill, CREAM, PLUM, 'A', 900)

# ---------- Salı 1 Aralık
def b1(t):  # 10:30 → 18:00 gündem teaser (sıcak saç tonları)
    def ill(c, d, t):
        tones = [((70, 40, 28), 'ESPRESSO'), ((226, 178, 96), 'BAL'), ((120, 24, 52), 'ŞARAP')]
        for j, (col, lab) in enumerate(tones):
            k = back((t - 0.1 - j * 0.25) / 0.45)
            if k <= 0: continue
            x = 450 + j * 240; y = 470 + 30 * math.sin(t * 2 + j) - (60 if j == 1 else 0); r = 120 * k
            d.ellipse([x - r - 10, y - r - 10, x + r + 10, y + r + 10], fill=CREAM)
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
            for w in range(3):
                d.arc([x - 70 * k, y - 80 * k + w * 45 * k, x + 70 * k, y - 20 * k + w * 45 * k], 200, 340, fill=(255, 255, 255), width=5)
            sticker(c, (x, y + r + 40), lab, F(BOLD, 30), PINK, PLUM, (-1) ** j * 4, back((t - 0.8 - j * 0.2) / 0.4), 22, 10)
    return promo(t, BERRY, (120, 12, 60), 'BU AKŞAM 18:00', (RED, CREAM),
                 [('Bu kış', F(BOLD, 116), CREAM), ('saçlar', F(ACC, 124), PINK), ('ısınıyor.', F(BOLD, 116), CREAM)],
                 ['Buz sarısı bitti. Hangi sıcak ton', 'sana yakışır? Akşam profilde.'], 'Takip et, kaçırma ›', ill, 'A', (CREAM, BERRY))

def b2(t):  # 13:00 D/Y saç yıkama
    return truefalse(t, PINK, BERRY, BERRY, PLUM, 'SAÇ TESTİ', ['"Saçı sık yıkamak', 'dökülmeyi', 'artırır."'], 'YANLIŞ!',
                     ['Günde 50–100 tel dökülmesi', 'normaldir. Yıkarken düşenler', 'zaten dökülecek tellerdir;', 'yıkamak dökülme yapmaz.'], fg1=PLUM)

def b3(t):  # 19:00 30'lara not — IMG_4232
    return photo_story(t, 'canta/IMG_4232.jpg', (0.5, 0.45), "30'LARA NOT", (PINK, PLUM),
                       [('Bordo + siyah:', F(BOLD, 110), 1040, CREAM), ('kışın kolay ikili.', F(ACC, 100), 1170, PINK)],
                       ('Siyah kombine bordo tek parça yeter.', 1360), 'Kaydet, dolabına bak ›')

# ---------- Çarşamba 2 Aralık
def c1(t):  # 10:30 → kuaför carousel
    def ill(c, d, t):
        sw = math.sin(t * 2.2) * 8
        tag = Image.new('RGBA', (400, 240), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
        td.polygon([(0, 120), (76, 12), (392, 12), (392, 228), (76, 228)], fill=CREAM)
        td.ellipse([46, 102, 80, 136], fill=PINK)
        td.text((240, 120), '? TL', font=F(BOLD, 92), fill=RED, anchor='mm')
        k = back((t - 0.1) / 0.5)
        if k > 0:
            tg = tag.resize((max(1, int(400 * k)), max(1, int(240 * k)))).rotate(-10 + sw, expand=True, resample=Image.BICUBIC)
            c.paste(tg, (int(560 - tg.width / 2), int(560 - tg.height / 2)), tg)
        scissors(d, 860, 470, 0.9, -1.0 + 0.2 * math.sin(t * 5), CREAM, PINK)
    return promo(t, PLUM, BERRY, 'KANDIRILMAMAK İÇİN', (PINK, PLUM),
                 [('Kuaförde', F(BOLD, 110), CREAM), ('kandırılmamak', F(ACC, 116), PINK), ('için 5 kural.', F(BOLD, 110), CREAM)],
                 ['Randevun varsa önce bunu oku.'], 'Yeni gönderi profilde ›', ill, 'B', (CREAM, PLUM))

def c2(t):  # 13:00 günün sorusu — kuaför
    def icon(c, d, t):
        k = back((t - 0.1) / 0.5)
        if k > 0: scissors(d, 830, 360, 0.8 * k, -0.8 + 0.25 * math.sin(t * 6), CREAM, PINK)
    return opts_story(t, BERRY, RED, 'GÜNÜN SORUSU', 'Kuaförden çıkınca', 'ilk ne yaparsın?',
                      ['Eve gidip yeniden yıkarım', 'Arabada selfie çekerim', 'Beğenmesem de "süper" derim', 'Kuaförü değiştiririm'],
                      'Harfini yanıtla, birlikte gülelim ›', 'A', icon)

def c3(t):  # 19:00 Aralık ilhamı — IMG_4237
    return photo_story(t, 'canta/IMG_4237.jpg', (0.5, 0.5), 'ARALIK İLHAMI', (PINK, PLUM),
                       [('Sade kombin,', F(BOLD, 116), 1040, CREAM), ('şakacı çanta.', F(ACC, 110), 1170, PINK)],
                       ('Düz kaban + renkli çanta: tek şaka yeter.', 1360), 'Kaydet, dolabına bak ›')

# ---------- Perşembe 3 Aralık
def d1(t):  # 10:30 40'lara not — el bakımı
    def ill(c, d, t):
        c47.bottle(c, t, 620 + 6 * math.sin(t * 2), 500, 1.1, CREAM, BERRY, PINK, 'EL KREMİ')
        for j in range(6):
            p = ((t * 0.7 + j * 0.166) % 1.0)
            x = 820 + (j % 3) * 70; y = 340 + p * 360
            d.ellipse([x - 16, y - 16, x + 16, y + 20], fill=(150, 200, 230)); d.polygon([(x - 15, y), (x, y - 34), (x + 15, y)], fill=(150, 200, 230))
        n = min(60, int(60 * ease((t - 0.5) / 2.0)))
        sticker(c, (880, 760), f'{n} sn içinde', F(BOLD, 34), RED, CREAM, 5, back((t - 0.4) / 0.4), 26, 12)
    return note_story(t, PLUM, BERRY, "40'LARA NOT", (PINK, PLUM),
                      [('Elini yıkadın mı?', F(BOLD, 92)), ('Hemen krem.', F(ACC, 112))],
                      ['Havluyla bastırarak kurula,', 'ten hâlâ hafif nemliyken sür:', 'krem nemi içeride tutar.'],
                      'Kaydet, kremi çantana at ›', ill, CREAM, PINK, 'B', 900)

def d2(t):  # 13:00 çanta düellosu
    return duel(t, PINK, BERRY, 'ÇANTA DÜELLOSU', 'Bordo mu, sarı mı?', 'canta/IMG_4233.jpg', 'canta/IMG_4236.jpg',
                'Bordo zincirli', 'Sarı eyer', cen=((0.5, 0.5), (0.5, 0.5)))

def d3(t):  # 19:00 ilişki — arkadaşını ara
    def ill(c, d, t):
        sh = math.sin(t * 40) * 7 if (t % 1.6) < 0.5 else 0
        x = 640 + sh
        for k in range(3):
            r = 150 + k * 44 + (t * 60 % 44)
            d.arc([640 - r, 520 - r, 640 + r, 520 + r], 300, 350, fill=PINK, width=8)
            d.arc([640 - r, 520 - r, 640 + r, 520 + r], 190, 240, fill=PINK, width=8)
        phone_body(d, x, 520, PLUM, PINK, 190, 360)
        d.ellipse([x - 44, 440, x + 44, 528], fill=BERRY)
        d.text((x, 600), 'Kanka arıyor', font=F(BOLD, 18), fill=PLUM, anchor='mm')
        for j in range(4):
            p = ((t * 0.5 + j * 0.25) % 1.0)
            hrt(d, 860 + 40 * math.sin(j * 2 + t * 2), 700 - p * 400, 30 + 10 * (j % 2), [CREAM, PINK, RED, CREAM][j])
    return note_story(t, BERRY, (120, 12, 60), 'PERŞEMBE NOTU', (PINK, PLUM),
                      [('Bugün bir', F(BOLD, 104)), ('arkadaşını', F(ACC, 116)), ('sebepsiz ara.', F(BOLD, 104))],
                      ['"Aklıma geldin" demek için', 'özel bir gün gerekmez.'],
                      'Aklına gelene şimdi gönder ›', ill, CREAM, PINK, 'A', 900)

# ---------- Cuma 4 Aralık
def e1(t):  # 10:30 → Yaş köşesi carousel
    def ill(c, d, t):
        cols = [PINK, RED, CREAM, GOLD]
        for j, lab in enumerate(["20'ler", "30'lar", "40'lar", '50+']):
            k = back((t - 0.2 - j * 0.25) / 0.4)
            if k <= 0: continue
            x = 560 + (j % 2) * 270; y = 360 + (j // 2) * 270 + int(14 * math.sin(t * 3 + j)); r = 120 * k
            d.ellipse([x - r, y - r, x + r, y + r], fill=cols[j])
            text_a(c, (x, y + 20 * k), lab, F(BOLD, max(6, int(54 * k))), PLUM, 1, anchor='ms')
    return promo(t, BERRY, (120, 12, 60), 'YAŞ KÖŞESİ', (PINK, PLUM),
                 [('Yaşına göre', F(BOLD, 104), CREAM), ('kış stilinde', F(ACC, 116), PINK), ('tek kural.', F(BOLD, 104), CREAM)],
                 ['Kaban, renk, atkı: seninki hangisi?'], 'Yeni gönderi profilde ›', ill, 'A', (CREAM, BERRY))

def e2(t):  # 13:00 D/Y göz altı
    return truefalse(t, PLUM, BERRY, BERRY, PLUM, 'CİLT TESTİ', ['"Göz altı morluğu', 'sadece', 'uykusuzluktan."'], 'YANLIŞ!',
                     ['Genetik, ince cilt, alerji ve', 'pigment de morluk yapar.', 'Uyku iyi gelir ama', 'tek sebep değil.'])

def e3(t):  # 19:00 20'lere not — IMG_4231
    return photo_story(t, 'ayakkabi/IMG_4231.jpg', (0.5, 0.5), "20'LERE NOT", (PINK, PLUM),
                       [('Kırmızı ayakkabı,', F(BOLD, 94), 1040, CREAM), ('gerisi sade.', F(ACC, 112), 1170, PINK)],
                       ('Cuma gecesi formülü: siyah + tek kırmızı.', 1360), 'Kaydet, cumaya hazırlan ›')

# ---------- Cumartesi 5 Aralık
def f1(t):  # 10:30 5 Aralık 1934
    c = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(c)
    blob(d, W + 40, 520, 420, t, PINK)
    blob(d, W + 60, 1880, 360, t, BERRY, 0.3)
    # sandık
    k = back((t - 0.2) / 0.5)
    if k > 0:
        bx, by = 800, 560
        d.rounded_rectangle([bx - 170 * k, by - 90 * k, bx + 170 * k, by + 170 * k], radius=int(24 * k) + 1, fill=BERRY)
        d.rounded_rectangle([bx - 190 * k, by - 120 * k, bx + 190 * k, by - 70 * k], radius=int(16 * k) + 1, fill=PLUM)
        d.rectangle([bx - 80 * k, by - 104 * k, bx + 80 * k, by - 88 * k], fill=CREAM)
        p = ((t - 0.8) % 1.8) / 1.8 if t > 0.8 else 0
        ey = by - 330 + 230 * ease(p * 1.3)
        if p < 0.78:
            d.rectangle([bx - 70, ey - 50, bx + 70, ey + 50], fill=CREAM, outline=RED, width=6)
            d.polygon([(bx - 70, ey - 50), (bx, ey + 5), (bx + 70, ey - 50)], outline=RED, fill=CREAM)
            d.line([(bx - 70, ey - 50), (bx, ey + 5), (bx + 70, ey - 50)], fill=RED, width=6)
        sparks(d, t, [(bx - 250, by - 200, 30, 0.9), (bx + 230, by + 120, 24, 1.2)], RED)
    sticker(c, (60 + F(BOLD, 32).getlength('5 ARALIK 1934') / 2 + 30, 860), '5 ARALIK 1934', F(BOLD, 32), RED, CREAM, -6, back((t - 0.2) / 0.4))
    stack(c, t, [('Türk kadını', F(BOLD, 104), 930, PLUM), ('seçme ve seçilme', F(ACC, 96), 1052, BERRY), ('hakkını kazandı.', F(BOLD, 96), 1170, PLUM)], t0=0.4)
    a = ease((t - 1.6) / 0.5)
    text_a(c, (76, 1320), 'Milletvekili seçimlerinde; Fransa\'dan 10,', F(MED, 40), PLUM, a)
    text_a(c, (76, 1376), 'İsviçre\'den 37 yıl önce.', F(MED, 40), PLUM, a)
    cta(c, t, (W // 2, 1540), 'Sesini kullanan kadınlara ›', BERRY, CREAM, 2.2, 36)
    logo(c, 'B', True); return c

def f2(t):  # 13:00 günün sorusu — ilişki
    def icon(c, d, t):
        k = back((t - 0.1) / 0.5)
        if k > 0:
            hrt(d, 760, 380, 110 * k * (1 + 0.06 * math.sin(t * 5)), RED)
            hrt(d, 910, 300, 60 * k * (1 + 0.06 * math.sin(t * 5 + 1)), PINK)
    return opts_story(t, PLUM, BERRY, 'GÜNÜN SORUSU', 'Bir ilişkide', 'olmazsa olmazın?',
                      ['Sadakat', 'Mizah', 'Uzun sohbetler', 'Kendime alan'], 'Harfini yanıtla, anonim paylaşalım ›', 'B', icon)

def f3(t):  # 19:00 Hafta sonu manifestosu
    c = Image.new('RGB', (W, H), PINK); d = ImageDraw.Draw(c)
    blob(d, -60, 520, 380, t, (236, 170, 192))
    blob(d, W + 40, 1860, 380, t, (236, 170, 192), 0.3)
    # çiçek
    k = back((t - 0.2) / 0.6)
    if k > 0:
        fx, fy = 800, 480
        d.line([(fx, fy + 40), (fx - 20, fy + 330)], fill=(70, 120, 70), width=12)
        d.ellipse([fx - 110, fy + 170, fx - 20, fy + 220], fill=(90, 150, 90))
        rot = t * 0.5
        for i in range(6):
            a = rot + i * math.pi / 3
            px, py = fx + 80 * k * math.cos(a), fy + 80 * k * math.sin(a)
            d.ellipse([px - 62 * k, py - 62 * k, px + 62 * k, py + 62 * k], fill=RED)
        d.ellipse([fx - 50 * k, fy - 50 * k, fx + 50 * k, fy + 50 * k], fill=GOLD)
    sparks(d, t, [(560, 380, 34, 0.8), (980, 700, 24, 1.1)], CREAM)
    sticker(c, (330, 860), 'HAFTA SONU MANİFESTOSU', F(BOLD, 30), BERRY, CREAM, -5, back((t - 0.2) / 0.4))
    stack(c, t, [('Kendine', F(BOLD, 116), 930, PLUM), ('aldığın çiçek', F(ACC, 116), 1065, BERRY), ('de çiçektir.', F(BOLD, 116), 1200, PLUM)], t0=0.4)
    text_a(c, (76, 1370), 'Bu hafta sonu kendine bir iyilik yap.', F(MED, 42), PLUM, ease((t - 1.9) / 0.5))
    cta(c, t, (W // 2, 1520), 'Bunu duymak isteyene gönder ›', BERRY, CREAM, 2.4, 34)
    logo(c, 'B', True); return c

# ---------- Pazar 6 Aralık
def g1(t):  # 10:30 Filtresiz — yastık kılıfı
    def ill(c, d, t):
        k = back((t - 0.1) / 0.5)
        if k <= 0: return
        cx, cy = 760, 520
        w, h = 300 * k, 190 * k
        d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], radius=int(90 * k) + 1, fill=CREAM)
        d.rounded_rectangle([cx - w + 30 * k, cy - h + 30 * k, cx + w - 30 * k, cy + h - 30 * k], radius=int(70 * k) + 1, outline=PINK, width=6)
        # lekeler sonra temizleniyor
        cl = ease((t - 1.4) / 0.8)
        for j, (dx, dy, r) in enumerate([(-120, -40, 34), (60, 30, 26), (150, -60, 20), (-30, 70, 22)]):
            rr = r * k * (1 - cl)
            if rr > 1: d.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr], fill=(214, 186, 170))
        if cl > 0.5:
            sparks(d, t, [(cx - 220, cy - 160, 30, 1.9), (cx + 240, cy + 130, 24, 2.1), (cx + 60, cy - 220, 20, 2.3)], GOLD)
        sticker(c, (cx + 170, cy + 250), '7 günde bir', F(BOLD, 34), GOLD, PLUM, 5, back((t - 1.0) / 0.4), 26, 12)
    return promo(t, BERRY, (120, 12, 60), 'FİLTRESİZ', (CREAM, BERRY),
                 [('Yastık kılıfını', F(BOLD, 104), CREAM), ('bugün', F(ACC, 120), PINK), ('değiştir.', F(BOLD, 104), CREAM)],
                 ['Yağ, ter ve makyaj kalıntısı birikir.', 'Sivilceye eğilimliysen en az haftada bir.'], 'Pazar rutinine ekle ›', ill, 'A', (CREAM, BERRY))

def g2(t):  # 13:00 manikür düellosu
    return duel(t, CREAM, BERRY, 'MANİKÜR DÜELLOSU', 'Aralıkta hangisi?', 'tirnak/IMG_4193.jpg', 'tirnak/IMG_4196.jpg',
                'Yeşil çizgi', 'Turuncu dalga', cen=((0.5, 0.45), (0.5, 0.5)))

def g3(t):  # 19:00 50'lere not — dudak kalemi
    def ill(c, d, t):
        cx, cy = 760, 500; s = 1.0
        up = [(cx - 230, cy), (cx - 120, cy - 70), (cx - 40, cy - 80), (cx, cy - 55), (cx + 40, cy - 80), (cx + 120, cy - 70), (cx + 230, cy)]
        lo = [(cx + 230, cy), (cx + 120, cy + 90), (cx, cy + 110), (cx - 120, cy + 90), (cx - 230, cy)]
        fill_a = ease((t - 2.0) / 0.8)
        if fill_a > 0:
            lay = Image.new('RGBA', c.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            ld.polygon(up + lo, fill=RED + (int(255 * fill_a),))
            c.paste(lay, (0, 0), lay)
            d.line([(cx - 230, cy), (cx - 100, cy + 12), (cx, cy + 6), (cx + 100, cy + 12), (cx + 230, cy)], fill=(150, 16, 40), width=6, joint='curve')
        pts = up + lo
        p = ease((t - 0.3) / 1.6); n = max(2, int(len(pts) * p))
        d.line(pts[:n], fill=BERRY, width=10, joint='curve')
        # kalem
        px, py = pts[n - 1]
        d.line([(px, py), (px + 110, py - 150)], fill=PLUM, width=30)
        d.polygon([(px - 8, py + 4), (px + 16, py - 18), (px - 2, py - 26)], fill=BERRY)
    return note_story(t, PINK, (236, 170, 192), "50'LERE NOT", (PLUM, CREAM),
                      [('Ruj yayılıyorsa', F(BOLD, 100)), ('önce kalem.', F(ACC, 116))],
                      ['Dudak sınırını rujuna yakın', 'tonda kalemle çiz, içini hafifçe', 'doldur, sonra rujunu sür.'],
                      'Kaydet, yarın dene ›', ill, PLUM, BERRY, 'B', 900)


fns = dict(a1=a1, a2=a2, a3=a3, b1=b1, b2=b2, b3=b3, c1=c1, c2=c2, c3=c3, d1=d1, d2=d2, d3=d3,
           e1=e1, e2=e2, e3=e3, f1=f1, f2=f2, f3=f3, g1=g1, g2=g2, g3=g3)
DATES = dict(a=('2026-11', '1130'), b=('2026-12', '1201'), c=('2026-12', '1202'), d=('2026-12', '1203'),
             e=('2026-12', '1204'), f=('2026-12', '1205'), g=('2026-12', '1206'))
SLOT = {'1': '1030', '2': '1300', '3': '1900'}
if __name__ == '__main__':
    arg = sys.argv[1]
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
    if arg == 'preview':
        tt = float(sys.argv[2]); keys = sys.argv[3].split(',')
        sh = Image.new('RGB', (len(keys) * 365 + 5, 655), 'white')
        for k, n in enumerate(keys):
            sh.paste(fns[n](tt).resize((360, 640)), (5 + k * 365, 5))
        sh.save(sys.argv[4], quality=85)
    else:
        for n in arg.split(','):
            fold, dt = DATES[n[0]]
            os.makedirs(f'{root}/{fold}', exist_ok=True)
            render(fns[n], f'{root}/{fold}/{dt}_story_{SLOT[n[1]]}.mp4', 6, (W, H))
            print('ok', n, flush=True)
