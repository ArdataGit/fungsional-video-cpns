import sys, os, math, cairo
sys.path.insert(0, '/home/claude/work'); sys.path.insert(0, '/home/claude/work/tiu')
from render import (W, H, FPS, BLUE, AMBER, NAVY, BG, WHITE, RED, GREEN, GREY,
                    clamp, prog, ease_out, ease_io, ease_back, lerp, font, text, wrap, para, rrect, pill, pop, check, cross, render_scene)
from tiu import PINK

BRAND = "fungsional.id"
COUNT = 10

def background(ctx):
    ctx.set_source_rgb(*BG); ctx.paint()
    ctx.set_source_rgba(*BLUE, 0.07); ctx.set_line_width(2)
    for x in range(0, W, 60): ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in range(0, H, 60): ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    font(ctx, 32)
    l1, l2 = "SOAL CPNS PRANATA HUMAS", "HOTS"
    a = ctx.text_extents(l1).x_advance + 52; b = ctx.text_extents(l2).x_advance + 52
    x0 = (W - (a + b + 14)) / 2
    pill(ctx, l1, x0 + a/2, 150, 32, BLUE, WHITE, padx=26, pady=16)
    pill(ctx, l2, x0 + a + 14 + b/2, 150, 32, AMBER, NAVY, padx=26, pady=16)
    text(ctx, BRAND, W/2, 230, 28, GREY, False)

def phone(ctx, cx, cy, s, t, st):
    a = ease_out(prog(t, st, 0.4))
    w, h = 300*s, 540*s
    rrect(ctx, cx - w/2, cy - h/2, w, h, 40*s); ctx.set_source_rgba(*NAVY, a); ctx.fill()
    rrect(ctx, cx - w/2 + 16*s, cy - h/2 + 50*s, w - 32*s, h - 100*s, 16*s); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    # video thumb
    rrect(ctx, cx - w/2 + 30*s, cy - h/2 + 70*s, w - 60*s, 200*s, 12*s); ctx.set_source_rgba(0.85, 0.88, 0.95, a); ctx.fill()
    ctx.move_to(cx - 25*s, cy - h/2 + 135*s); ctx.line_to(cx + 30*s, cy - h/2 + 170*s); ctx.line_to(cx - 25*s, cy - h/2 + 205*s)
    ctx.close_path(); ctx.set_source_rgba(*RED, a); ctx.fill()
    n = int(12000 * ease_out(prog(t, st + 0.5, 2.5)))
    text(ctx, "VIRAL", cx, cy - h/2 + 330*s, 44*s, RED, True, 'c', a)
    text(ctx, f"{n:,}".replace(",", ".") + " share", cx, cy - h/2 + 390*s, 34*s, NAVY, True, 'c', a)
    for i in range(3):
        ctx.save(); aa = pop(ctx, t, st + 1.0 + i*0.4, cx + (i - 1)*70*s, cy + 150*s, 0.3)
        ctx.arc(cx + (i - 1)*70*s, cy + 150*s, 22*s, 0, 2*math.pi); ctx.set_source_rgba(*PINK, aa); ctx.fill(); ctx.restore()

# ---------------- scenes ----------------
def s_hook(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.1, W/2, 420)
    pill(ctx, "KOMUNIKASI KRISIS", W/2, 420, 46, NAVY, WHITE, alpha=a); ctx.restore()
    ctx.save(); a = pop(ctx, t, 0.4, W/2, 570)
    text(ctx, "ISU VIRAL,", W/2, 590, 110, NAVY, True, 'c', a); ctx.restore()
    ctx.save(); a = pop(ctx, t, 0.7, W/2, 710)
    pill(ctx, "HUMAS HARUS APA?", W/2, 710, 88, AMBER, NAVY, padx=40, pady=26, alpha=a, rot=-0.04); ctx.restore()
    p = ease_out(prog(t, 1.2, 0.5))
    para(ctx, "Soal CPNS Pranata Humas yang sering bikin salah pilih!", W/2, 880 + 30*(1-p), 44, 880, NAVY, False, alpha=p)
    phone(ctx, W/2, 1230, 0.62, t, 1.5)
s_hook.dur = 5.0
s_hook.ev = [(0.1, 'pop'), (0.4, 'pop'), (0.7, 'pop'), (1.5, 'whoosh'), (2.5, 'tick'), (2.9, 'tick'), (3.3, 'tick')]

QTEXT = ("Sebuah video yang menunjukkan antrean panjang dan petugas yang dinilai tidak ramah di kantor pelayanan "
         "instansi Anda viral. Dalam 3 jam, video dibagikan ribuan kali dan media mulai meminta konfirmasi. "
         "Sebagai Pranata Humas, langkah PALING TEPAT adalah ...")
OPTS = [('A', "Menunggu investigasi internal selesai sebelum memberi pernyataan apa pun"),
        ('B', "Meminta pengunggah menghapus video karena merugikan citra instansi"),
        ('C', "Segera merilis holding statement: mengakui keluhan, sedang ditelusuri, dan update berkala"),
        ('D', "Memperbanyak konten positif untuk menenggelamkan isu tersebut"),
        ('E', "Membantah video karena tidak mencerminkan pelayanan sehari-hari")]

def opt_card(ctx, k, s, y, a=1.0, state=None):
    h = 112
    rrect(ctx, 50, y, W - 100, h, 22)
    fill = (0.88, 0.97, 0.92) if state == 'good' else WHITE
    ctx.set_source_rgba(*fill, a); ctx.fill_preserve()
    ctx.set_source_rgba(*(GREEN if state == 'good' else BLUE), (0.9 if state == 'good' else 0.25)*a)
    ctx.set_line_width(5 if state == 'good' else 3); ctx.stroke()
    col = GREEN if state == 'good' else AMBER
    ctx.arc(105, y + h/2, 32, 0, 2*math.pi); ctx.set_source_rgba(*col, a); ctx.fill()
    text(ctx, k, 105, y + h/2 + 12, 34, WHITE if state == 'good' else NAVY, True, 'c', a)
    lines = wrap(ctx, s, 31, W - 260, False)
    y0 = y + h/2 - (len(lines) - 1)*19 + 10
    for i, ln in enumerate(lines):
        text(ctx, ln, 155, y0 + i*38, 31, NAVY, False, 'l', a)

CD_START = 1.8
def s_soal(ctx, t):
    background(ctx)
    p = ease_out(prog(t, 0, 0.4))
    rrect(ctx, 50, 280, W - 100, 420, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill_preserve()
    ctx.set_source_rgba(*BLUE, 0.25*p); ctx.set_line_width(3); ctx.stroke()
    para(ctx, QTEXT, 85, 345, 35, 790, NAVY, False, 1.38, p, 'l')
    for i, (k, s) in enumerate(OPTS):
        y = 725 + i*126
        ctx.save(); a = pop(ctx, t, 0.6 + i*0.15, W/2, y + 56); opt_card(ctx, k, s, y, a); ctx.restore()
    if t > CD_START:
        rem = clamp(1 - (t - CD_START)/COUNT)
        cx, cy, r = 960, 330, 56
        ctx.arc(cx, cy, r + 6, 0, 2*math.pi); ctx.set_source_rgb(*BG); ctx.fill()
        ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.set_line_width(12); ctx.set_source_rgb(*RED)
        ctx.arc(cx, cy, r, -math.pi/2, -math.pi/2 + 2*math.pi*rem); ctx.stroke()
        n = max(0, math.ceil(COUNT - (t - CD_START)))
        text(ctx, str(n), cx, cy + 21, 56, NAVY)
        a = ease_out(prog(t, CD_START + 2, 0.5))
        text(ctx, "Butuh waktu lebih? Pause dulu!", W/2, 1395, 32, GREY, True, 'c', a)
s_soal.dur = CD_START + COUNT + 0.4
s_soal.ev = [(0.6 + i*0.15, 'pop') for i in range(5)] + [(CD_START + i, 'tick') for i in range(COUNT)]

PRIN = [("CEPAT", "Respons di golden hour, jangan diam", BLUE),
        ("EMPATI & JUJUR", "Akui keluhan, jangan bantah / tutupi", PINK),
        ("TERBUKA", "Janjikan informasi & update berkala", GREEN)]
def s_kunci(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 330)
    pill(ctx, "KUNCI: 3 PRINSIP KOMUNIKASI KRISIS", W/2, 330, 40, NAVY, WHITE, alpha=a); ctx.restore()
    a = ease_out(prog(t, 0.4, 0.4))
    para(ctx, "Jawaban yang benar harus memenuhi KETIGANYA:", W/2, 450, 40, 940, GREY, True, alpha=a)
    for i, (title, sub, col) in enumerate(PRIN):
        y = 560 + i*240
        ctx.save(); a = pop(ctx, t, 0.9 + i*1.3, W/2, y + 95)
        rrect(ctx, 60, y, W - 120, 190, 32); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
        ctx.set_source_rgba(*col, a); ctx.set_line_width(6); ctx.stroke()
        ctx.arc(150, y + 95, 52, 0, 2*math.pi); ctx.set_source_rgba(*col, a); ctx.fill()
        text(ctx, str(i + 1), 150, y + 115, 58, WHITE, True, 'c', a)
        text(ctx, title, 235, y + 85, 54, col, True, 'l', a)
        text(ctx, sub, 235, y + 140, 32, NAVY, True, 'l', a)
        ctx.restore()
s_kunci.dur = 6.6
s_kunci.ev = [(0.0, 'pop')] + [(0.9 + i*1.3, 'pop') for i in range(3)]

SHORT = [('A', "Tunggu investigasi"), ('B', "Minta video dihapus"), ('C', "Holding statement"),
         ('D', "Tenggelamkan isu"), ('E', "Bantah video")]
MARKS = {'A': (0, 0, 0), 'B': (1, 0, 0), 'C': (1, 1, 1), 'D': (1, 0, 0), 'E': (1, 0, 0)}
def s_cek(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 320)
    pill(ctx, "CEK SETIAP PILIHAN", W/2, 320, 50, BLUE, WHITE, alpha=a); ctx.restore()
    x0, y0, rh = 50, 420, 150
    cols_x = [620, 790, 960]
    heads = [("CEPAT", BLUE), ("EMPATI", PINK), ("TERBUKA", GREEN)]
    for (hname, col), cx in zip(heads, cols_x):
        pill(ctx, hname, cx, y0 + 10, 26, col, WHITE, padx=14, pady=10)
    for i, (k, s) in enumerate(SHORT):
        y = y0 + 60 + i*rh
        st = 0.6 + i*1.5
        good = (k == 'C') and t > 8.4
        a = ease_out(prog(t, st, 0.3))
        rrect(ctx, x0, y, W - 100, rh - 20, 24)
        ctx.set_source_rgba(*((0.88, 0.97, 0.92) if good else WHITE), a); ctx.fill_preserve()
        ctx.set_source_rgba(*(GREEN if good else BLUE), (0.9 if good else 0.25)*a); ctx.set_line_width(5 if good else 3); ctx.stroke()
        ctx.arc(x0 + 55, y + (rh - 20)/2, 30, 0, 2*math.pi); ctx.set_source_rgba(*(GREEN if good else AMBER), a); ctx.fill()
        text(ctx, k, x0 + 55, y + (rh - 20)/2 + 11, 32, WHITE if good else NAVY, True, 'c', a)
        text(ctx, s, x0 + 105, y + (rh - 20)/2 + 12, 34, NAVY, True, 'l', a)
        for j, (cx, mk) in enumerate(zip(cols_x, MARKS[k])):
            mt = st + 0.35 + j*0.25
            if t > mt:
                ctx.save(); aa = pop(ctx, t, mt, cx, y + (rh - 20)/2, 0.3)
                (check if mk else cross)(ctx, cx, y + (rh - 20)/2, 30, GREEN if mk else RED)
                ctx.restore()
    if t > 8.4:
        a = ease_out(prog(t, 8.4, 0.4))
        para(ctx, "Hanya C yang lolos ketiga prinsip!", W/2, 1260, 44, 940, GREEN, True, alpha=a)
s_cek.dur = 10.2
s_cek.ev = [(0.0, 'pop')] + [(0.6 + i*1.5 + 0.35 + j*0.25, 'ding' if MARKS[k][j] else 'buzz')
                             for i, (k, _) in enumerate(SHORT) for j in range(3)] + [(8.4, 'tada')]

def s_jawab(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 470, 0.5)
    rrect(ctx, 150, 330, W - 300, 260, 40); ctx.set_source_rgba(*AMBER, a); ctx.fill()
    text(ctx, "JAWABAN:", W/2, 420, 52, NAVY, True, 'c', a)
    text(ctx, "C", W/2, 545, 110, NAVY, True, 'c', a); ctx.restore()
    ctx.save(); a = pop(ctx, t, 0.6, W/2, 760); opt_card(ctx, 'C', OPTS[2][1], 700, a, 'good'); ctx.restore()
    a = ease_out(prog(t, 1.4, 0.4))
    pill(ctx, "Apa itu holding statement?", W/2, 920, 38, NAVY, WHITE, alpha=a)
    a = ease_out(prog(t, 2.0, 0.4))
    para(ctx, "Pernyataan awal yang dirilis cepat saat fakta belum lengkap, supaya publik tahu instansi peduli dan sedang bertindak.",
         W/2, 1030, 38, 900, NAVY, False, 1.35, a)
s_jawab.dur = 6.4
s_jawab.ev = [(0.0, 'tada'), (0.6, 'pop'), (1.4, 'pop')]

def s_tips(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 330)
    pill(ctx, "JEBAKAN SOAL HOTS HUMAS", W/2, 330, 50, RED, WHITE, alpha=a); ctx.restore()
    tips = [("Opsi DIAM / menunggu", False), ("Opsi menghapus / menutupi isu", False),
            ("Opsi membantah tanpa data", False), ("Pilih: cepat + empati + terbuka", True)]
    for i, (s, ok) in enumerate(tips):
        y = 500 + i*170
        ctx.save(); a = pop(ctx, t, 0.4 + i*0.7, W/2, y)
        rrect(ctx, 60, y - 65, W - 120, 130, 30); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
        ctx.set_source_rgba(*(GREEN if ok else RED), 0.6*a); ctx.set_line_width(4); ctx.stroke()
        if a > 0.3: (check if ok else cross)(ctx, 140, y, 38, GREEN if ok else RED)
        text(ctx, s, 205, y + 15, 40, NAVY, True, 'l', a); ctx.restore()
    a = ease_out(prog(t, 3.6, 0.4))
    para(ctx, "Simpan & share ke teman seperjuangan!", W/2, 1260, 44, 940, BLUE, True, alpha=a)
s_tips.dur = 6.6
s_tips.ev = [(0.0, 'buzz')] + [(0.4 + i*0.7, 'pop') for i in range(4)] + [(3.6, 'tick')]

def s_cta(ctx, t):
    ctx.set_source_rgb(*BLUE); ctx.paint()
    ctx.set_source_rgba(1, 1, 1, 0.06); ctx.set_line_width(2)
    for x in range(0, W, 60): ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in range(0, H, 60): ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    p = ease_out(prog(t, 0.0, 0.5))
    para(ctx, "Mau latihan ratusan soal HOTS Pranata Humas lainnya?", W/2, 430 + 40*(1-p), 60, 920, WHITE, True, 1.2, p)
    items = ["500+ prediksi soal CPNS Pranata Humas", "Latihan sesuai kisi-kisi terbaru", "Modul soal + pembahasan", "Modul materi lengkap"]
    for i, s in enumerate(items):
        y = 680 + i*82
        ctx.save(); a = pop(ctx, t, 0.6 + i*0.3, 170, y)
        check(ctx, 170, y, 26, GREEN); ctx.restore()
        a = ease_out(prog(t, 0.6 + i*0.3, 0.3))
        text(ctx, s, 220, y + 13, 38, WHITE, True, 'l', a)
    a = ease_out(prog(t, 1.9, 0.4))
    text(ctx, "Paket Pranata Hubungan Masyarakat", W/2, 1080, 40, AMBER, True, 'c', a)
    ctx.save(); a = pop(ctx, t, 2.3, W/2, 1210, 0.5)
    sc = 1 + 0.04*math.sin(max(0, t - 2.8)*6)
    pill(ctx, "Beli paketnya di fungsional.id", W/2, 1210, 50, AMBER, NAVY, padx=46, pady=32, alpha=a, scale=sc)
    ctx.restore()
    a = ease_out(prog(t, 3.2, 0.4))
    para(ctx, "Follow buat soal HOTS berikutnya!", W/2, 1380, 40, 900, WHITE, False, alpha=a)
s_cta.dur = 7.0
s_cta.ev = [(0.0, 'whoosh')] + [(0.6 + i*0.3, 'tick') for i in range(4)] + [(2.3, 'tada'), (3.2, 'pop')]

SCENES = [s_hook, s_soal, s_kunci, s_cek, s_jawab, s_tips, s_cta]

def still(fn, t, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fn(cairo.Context(surf), t); surf.write_to_png(path)

if __name__ == '__main__':
    mode = sys.argv[1]
    os.chdir('/home/claude/work/humas')
    if mode == 'stills':
        os.makedirs('stills', exist_ok=True)
        for fn in SCENES:
            still(fn, fn.dur - 0.3, f'stills/{fn.__name__}.png')
    elif mode == 'render':
        os.makedirs('scenes', exist_ok=True)
        with open('scenes/list.txt', 'w') as f:
            for i, fn in enumerate(SCENES):
                render_scene(fn, f'scenes/{i}.mp4'); f.write(f"file '{i}.mp4'\n")
    elif mode == 'events':
        t0 = 0; out = []
        for fn in SCENES:
            out += [(round(t0 + a, 3), k) for a, k in fn.ev]; t0 += fn.dur
        print(repr((out, t0)))
