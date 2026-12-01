import sys, os, math, cairo
sys.path.insert(0, '/home/claude/work')
from render import (W, H, FPS, BLUE, AMBER, NAVY, BG, WHITE, RED, GREEN, GREY, FILL,
                    clamp, prog, ease_out, ease_io, ease_back, lerp, font, text, wrap, para,
                    rrect, pill, pop, check, render_scene, typed)

BRAND = "fungsional.id"
PINK = (0xE0/255, 0x5A/255, 0x9C/255)   # wanita
MALE = BLUE

def background(ctx):
    ctx.set_source_rgb(*BG); ctx.paint()
    ctx.set_source_rgba(*BLUE, 0.07); ctx.set_line_width(2)
    for x in range(0, W, 60): ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in range(0, H, 60): ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    font(ctx, 34)
    a = ctx.text_extents("TIU CPNS 2026").x_advance + 56
    b = ctx.text_extents("TRIK KILAT").x_advance + 56
    x0 = (W - (a + b + 14)) / 2
    pill(ctx, "TIU CPNS 2026", x0 + a/2, 150, 34, BLUE, WHITE, padx=28, pady=16)
    pill(ctx, "TRIK KILAT", x0 + a + 14 + b/2, 150, 34, AMBER, NAVY, padx=28, pady=16)
    text(ctx, BRAND, W/2, 232, 28, GREY, False)

def frac(ctx, num, den, cx, cy, size, color=NAVY, alpha=1.0, gap=0.2):
    """fraction centred at cx; cy = bar position"""
    font(ctx, size)
    w = max(ctx.text_extents(str(num)).x_advance, ctx.text_extents(str(den)).x_advance) + size*0.3
    text(ctx, str(num), cx, cy - size*gap, size, color, True, 'c', alpha)
    text(ctx, str(den), cx, cy + size*(0.68 + gap), size, color, True, 'c', alpha)
    ctx.set_source_rgba(*color, alpha); ctx.set_line_width(max(3, size*0.07))
    ctx.move_to(cx - w/2, cy); ctx.line_to(cx + w/2, cy); ctx.stroke()
    return w

def person(ctx, x, y, s, color, alpha=1.0):
    ctx.set_source_rgba(*color, alpha)
    ctx.arc(x, y - s*0.32, s*0.2, 0, 2*math.pi); ctx.fill()
    ctx.new_sub_path()
    ctx.arc(x, y + s*0.28, s*0.34, math.pi, 2*math.pi)
    ctx.line_to(x + s*0.34, y + s*0.42); ctx.line_to(x - s*0.34, y + s*0.42); ctx.close_path(); ctx.fill()

def crowd(ctx, n, cols, x0, y0, step, color, t, start, per=0.012):
    for i in range(n):
        r, c = divmod(i, cols)
        p = ease_back(prog(t, start + i*per, 0.3))
        if p <= 0: continue
        cx, cy = x0 + c*step, y0 + r*step
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(p, .001), max(p, .001))
        person(ctx, 0, 0, step*0.9, color); ctx.restore()

def clock(ctx, cx, cy, r, label, color=NAVY, alpha=1.0, spin=0.0):
    ctx.set_source_rgba(1, 1, 1, alpha); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.fill_preserve()
    ctx.set_source_rgba(*color, alpha); ctx.set_line_width(5); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx, cy); ctx.line_to(cx + r*0.55*math.sin(spin), cy - r*0.55*math.cos(spin)); ctx.stroke()
    ctx.move_to(cx, cy); ctx.line_to(cx + r*0.75*math.sin(spin*12), cy - r*0.75*math.cos(spin*12)); ctx.stroke()
    text(ctx, label, cx, cy + r + 44, 38, color, True, 'c', alpha)

# ---------------- scenes ----------------
def s_hook(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.1, W/2, 560)
    pill(ctx, "SOAL CERITA PERBANDINGAN", W/2, 560, 42, NAVY, WHITE, alpha=a); ctx.restore()
    ctx.save(); a = pop(ctx, t, 0.4, W/2, 720)
    text(ctx, "JANGAN PAKAI", W/2, 740, 100, NAVY, True, 'c', a); ctx.restore()
    ctx.save(); a = pop(ctx, t, 0.7, W/2, 860)
    pill(ctx, "RUMUS RIBET!", W/2, 860, 118, AMBER, NAVY, padx=46, pady=26, alpha=a, rot=-0.04); ctx.restore()
    p = ease_out(prog(t, 1.3, 0.5))
    para(ctx, "Pakai trik JAM-ORANG, soal kerja bareng beres dalam 30 detik", W/2, 1040 + 30*(1-p), 46, 880, NAVY, False, alpha=p)
    crowd(ctx, 12, 6, W/2 - 5*45 - 200, 1230, 90, MALE, t, 1.8, 0.05)
    crowd(ctx, 6, 3, W/2 + 130, 1230, 90, PINK, t, 2.2, 0.05)
s_hook.dur = 4.6
s_hook.ev = [(0.1, 'pop'), (0.4, 'pop'), (0.7, 'pop'), (1.8, 'whoosh')]

OPTS = [('A', 1, 2), ('B', 1, 3), ('C', 2, 3), ('D', 1, 4), ('E', 3, 4)]
OPT_POS = {'A': (250, 900), 'B': (250, 1060), 'C': (250, 1220), 'D': (720, 900), 'E': (720, 1060)}
QTEXT = ("Diketahui 60 pria dapat menyelesaikan sebuah pekerjaan selama 5 jam. "
         "Sedangkan 15 wanita dapat menyelesaikan pekerjaan selama 8 jam. "
         "Berapa bagian pekerjaan yang dapat diselesaikan oleh 25 pria dan 30 wanita dalam waktu 2 jam?")

def option(ctx, k, n, d, a=1.0, hl=None):
    cx, cy = OPT_POS[k]
    col = AMBER if hl is None else hl
    ctx.arc(cx - 80, cy, 40, 0, 2*math.pi); ctx.set_source_rgba(*col, a); ctx.fill()
    text(ctx, k, cx - 80, cy + 15, 42, NAVY if hl is None else WHITE, True, 'c', a)
    frac(ctx, n, d, cx + 20, cy, 50, NAVY, a)

def s_soal(ctx, t):
    background(ctx)
    p = ease_out(prog(t, 0, 0.4))
    ctx.save(); ctx.translate(0, -60*(1-p))
    rrect(ctx, 50, 290, W-100, 500, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill_preserve()
    ctx.set_source_rgba(*BLUE, 0.25*p); ctx.set_line_width(3); ctx.stroke()
    para(ctx, QTEXT, 95, 370, 40, W-190, NAVY, False, 1.4, p, 'l')
    ctx.restore()
    for i, (k, n, d) in enumerate(OPTS):
        cx, cy = OPT_POS[k]
        ctx.save(); a = pop(ctx, t, 0.8 + i*0.2, cx, cy); option(ctx, k, n, d, a); ctx.restore()
    if t > 2.5:
        rem = clamp(1 - (t - 2.5)/5.0)
        cx, cy, r = 720, 1230, 62
        ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.set_line_width(12); ctx.set_source_rgb(*RED)
        ctx.arc(cx, cy, r, -math.pi/2, -math.pi/2 + 2*math.pi*rem); ctx.stroke()
        n = max(0, math.ceil(5 - (t - 2.5)))
        text(ctx, str(n), cx, cy + 22, 64, NAVY)
        text(ctx, "Coba jawab!", cx + 150, cy + 14, 32, GREY, True)
s_soal.dur = 8.0
s_soal.ev = [(0.8 + i*0.2, 'pop') for i in range(5)] + [(2.5 + i, 'tick') for i in range(5)]

def s_konsep(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 320)
    pill(ctx, "TRIK: HITUNG JAM-ORANG", W/2, 320, 52, BLUE, WHITE, alpha=a); ctx.restore()
    # pria
    crowd(ctx, 60, 12, 90, 440, 50, MALE, t, 0.4, 0.015)
    a = ease_out(prog(t, 1.4, 0.4))
    clock(ctx, 900, 510, 60, "5 jam", NAVY, a, spin=max(0, t-1.4)*2)
    a = ease_out(prog(t, 2.0, 0.4))
    text(ctx, "60 pria × 5 jam = 300 jam-pria", W/2, 760, 50, NAVY, True, 'c', a)
    # wanita
    crowd(ctx, 15, 5, 290, 900, 60, PINK, t, 3.2, 0.04)
    a = ease_out(prog(t, 3.8, 0.4))
    clock(ctx, 840, 960, 60, "8 jam", NAVY, a, spin=max(0, t-3.8)*2)
    a = ease_out(prog(t, 4.6, 0.4))
    text(ctx, "15 wanita × 8 jam = 120 jam-wanita", W/2, 1180, 48, NAVY, True, 'c', a)
    if t > 6.0:
        ctx.save(); a = pop(ctx, t, 6.0, W/2, 1330)
        rrect(ctx, 70, 1250, W-140, 170, 30); ctx.set_source_rgba(*NAVY, a); ctx.fill()
        text(ctx, "1 pekerjaan = 300 jam-pria", W/2, 1318, 48, WHITE, True, 'c', a)
        text(ctx, "= 120 jam-wanita", W/2, 1385, 48, AMBER, True, 'c', a)
        ctx.restore()
s_konsep.dur = 10.0
s_konsep.ev = [(0.0, 'pop'), (0.4, 'whoosh'), (2.0, 'tick'), (3.2, 'whoosh'), (4.6, 'tick'), (6.0, 'ding')]

def calc_card(ctx, t, st, top, color, who, n, jam, total, num, den, sn, sd):
    ctx.save(); a = pop(ctx, t, st, W/2, top + 200)
    rrect(ctx, 60, top, W-120, 420, 34); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
    ctx.set_source_rgba(*color, a); ctx.set_line_width(6); ctx.stroke()
    person(ctx, 130, top + 75, 70, color, a)
    text(ctx, f"{n} {who} × {jam} jam", 190, top + 95, 50, NAVY, True, 'l', a)
    ctx.restore()
    a = ease_out(prog(t, st + 1.0, 0.4))
    text(ctx, f"= {num} jam-{who}", 190, top + 170, 46, color, True, 'l', a)
    a = ease_out(prog(t, st + 2.2, 0.4))
    if a > 0:
        text(ctx, "Bagian kerja =", 110, top + 320, 44, NAVY, True, 'l', a)
        frac(ctx, num, den, 520, top + 305, 56, NAVY, a)
        text(ctx, "=", 640, top + 325, 56, NAVY, True, 'c', a)
    a = ease_out(prog(t, st + 3.0, 0.4))
    if a > 0:
        ctx.save(); ctx.translate(780, top + 305); s = ease_back(prog(t, st+3.0, 0.4)); ctx.scale(max(s,.001), max(s,.001))
        rrect(ctx, -70, -95, 140, 190, 24); ctx.set_source_rgba(*color, a); ctx.fill()
        frac(ctx, sn, sd, 0, 0, 62, WHITE, a); ctx.restore()

def s_hitung(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 320)
    pill(ctx, "SEKARANG 2 JAM KERJA", W/2, 320, 52, BLUE, WHITE, alpha=a); ctx.restore()
    calc_card(ctx, t, 0.4, 420, MALE, "pria", 25, 2, 300, 50, 300, 1, 6)
    calc_card(ctx, t, 4.4, 890, PINK, "wanita", 30, 2, 120, 60, 120, 1, 2)
s_hitung.dur = 9.4
s_hitung.ev = [(0.0, 'pop'), (0.4, 'pop'), (3.4, 'ding'), (4.4, 'pop'), (7.4, 'ding')]

def s_jumlah(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 320)
    pill(ctx, "TINGGAL DIJUMLAH", W/2, 320, 52, BLUE, WHITE, alpha=a); ctx.restore()
    # bar of 6
    bx, by, bw, bh = 90, 470, W-180, 130
    seg = bw / 6
    for i in range(6):
        rrect(ctx, bx + i*seg + 4, by, seg - 8, bh, 16); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgba(*GREY, 0.6); ctx.set_line_width(3); ctx.stroke()
    fills = [(0, MALE, 0.5), (1, PINK, 1.5), (2, PINK, 1.7), (3, PINK, 1.9)]
    for i, col, st in fills:
        p = ease_out(prog(t, st, 0.3))
        if p > 0:
            rrect(ctx, bx + i*seg + 4, by + bh*(1-p), seg - 8, bh*p, 16); ctx.set_source_rgb(*col); ctx.fill()
    a = ease_out(prog(t, 0.6, 0.3)); text(ctx, "pria 1/6", bx + seg/2, by + bh + 60, 34, MALE, True, 'c', a)
    a = ease_out(prog(t, 2.0, 0.3)); text(ctx, "wanita 3/6 (= 1/2)", bx + seg*2.5, by + bh + 60, 34, PINK, True, 'c', a)
    # equation
    y = 860
    a = ease_out(prog(t, 2.8, 0.4))
    if a > 0:
        frac(ctx, 1, 6, 200, y, 64, MALE, a); text(ctx, "+", 300, y + 22, 64, NAVY, True, 'c', a)
        frac(ctx, 1, 2, 400, y, 64, PINK, a); text(ctx, "=", 500, y + 22, 64, NAVY, True, 'c', a)
    a = ease_out(prog(t, 3.6, 0.4))
    if a > 0:
        frac(ctx, "1 + 3", 6, 640, y, 64, NAVY, a); text(ctx, "=", 760, y + 22, 64, NAVY, True, 'c', a)
        frac(ctx, 4, 6, 860, y, 64, NAVY, a)
    a = ease_out(prog(t, 4.6, 0.4))
    if a > 0:
        text(ctx, "Disederhanakan:", W/2 - 120, y + 200, 46, GREY, True, 'c', a)
        frac(ctx, 2, 3, W/2 + 170, y + 182, 72, GREEN, a)
    if t >= 6.0:
        ctx.save(); a = pop(ctx, t, 6.0, W/2, 1330, 0.5)
        rrect(ctx, 170, 1200, W-340, 230, 40); ctx.set_source_rgba(*AMBER, a); ctx.fill()
        text(ctx, "JAWABAN:", W/2, 1280, 50, NAVY, True, 'c', a)
        text(ctx, "C.", W/2 - 70, 1385, 90, NAVY, True, 'c', a)
        frac(ctx, 2, 3, W/2 + 60, 1350, 56, NAVY, a)
        ctx.restore()
s_jumlah.dur = 9.0
s_jumlah.ev = [(0.0, 'pop'), (0.5, 'tick'), (1.5, 'tick'), (1.7, 'tick'), (1.9, 'tick'), (2.8, 'pop'), (3.6, 'pop'), (4.6, 'ding'), (6.0, 'tada')]

def s_rangkum(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 320)
    pill(ctx, "INGAT RUMUSNYA", W/2, 320, 56, BLUE, WHITE, alpha=a); ctx.restore()
    ctx.save(); a = pop(ctx, t, 0.4, W/2, 640)
    rrect(ctx, 60, 440, W-120, 420, 34); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
    ctx.set_source_rgba(*NAVY, a); ctx.set_line_width(6); ctx.stroke()
    text(ctx, "Bagian kerja =", W/2, 540, 52, NAVY, True, 'c', a)
    frac(ctx, "orang × jam (baru)", "orang × jam (1 pekerjaan)", W/2, 660, 46, BLUE, a, gap=0.45)
    ctx.restore()
    steps = ["1. Ubah semua jadi JAM-ORANG", "2. Bagi dengan jam-orang 1 pekerjaan", "3. Jumlahkan bagiannya"]
    for i, s in enumerate(steps):
        a = ease_out(prog(t, 1.4 + i*0.7, 0.4))
        text(ctx, s, 90, 980 + i*90, 44, NAVY, True, 'l', a)
    a = ease_out(prog(t, 4.0, 0.4))
    para(ctx, "Simpan & share ke teman pejuang NIP!", W/2, 1340, 44, 940, BLUE, True, alpha=a)
s_rangkum.dur = 7.0
s_rangkum.ev = [(0.0, 'pop'), (0.4, 'ding'), (1.4, 'tick'), (2.1, 'tick'), (2.8, 'tick'), (4.0, 'pop')]

def s_cta(ctx, t):
    ctx.set_source_rgb(*BLUE); ctx.paint()
    ctx.set_source_rgba(1, 1, 1, 0.06); ctx.set_line_width(2)
    for x in range(0, W, 60): ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in range(0, H, 60): ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    p = ease_out(prog(t, 0.0, 0.5))
    para(ctx, "Mau latihan soal TIU CPNS 2026 lainnya?", W/2, 620 + 40*(1-p), 66, 900, WHITE, True, alpha=p)
    ctx.save(); a = pop(ctx, t, 0.7, W/2, 960, 0.5)
    sc = 1 + 0.04*math.sin(max(0, t-1.3)*6)
    pill(ctx, BRAND, W/2, 960, 74, AMBER, NAVY, padx=60, pady=34, alpha=a, scale=sc)
    ctx.restore()
    a = ease_out(prog(t, 1.4, 0.4))
    para(ctx, "Tryout CAT SKD + pembahasan trik cepat", W/2, 1130, 40, 900, WHITE, False, alpha=a)
    a = ease_out(prog(t, 2.2, 0.4))
    para(ctx, "Follow buat soal berikutnya!", W/2, 1300, 50, 900, AMBER, True, alpha=a)
s_cta.dur = 5.5
s_cta.ev = [(0.0, 'whoosh'), (0.7, 'tada'), (2.2, 'pop')]

SCENES = [s_hook, s_soal, s_konsep, s_hitung, s_jumlah, s_rangkum, s_cta]

def still(fn, t, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fn(cairo.Context(surf), t); surf.write_to_png(path)

if __name__ == '__main__':
    mode = sys.argv[1]
    os.chdir('/home/claude/work/tiu')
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
