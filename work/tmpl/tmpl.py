"""Template video soal HOTS CPNS: konten di tengah layar (DY), 1080x1920."""
import sys, os, math, cairo
for p in ['/home/claude/work', '/home/claude/work/tiu', '/home/claude/work/humas']: sys.path.insert(0, p)
from render import (W, H, FPS, BLUE, AMBER, NAVY, BG, WHITE, RED, GREEN, GREY,
                    clamp, prog, ease_out, ease_io, ease_back, lerp, font, text, wrap, para, rrect, pill, pop, check, cross, render_scene)
from tiu import PINK, person
from humas import opt_card

DY = 170
BRAND = "fungsional.id"

class Cfg:
    header = "SOAL CPNS"
    qtext = ""
    opts = []
    ans = 'A'
    paket = "Paket"
    paket_sub = None
    cta_q = "Mau latihan soal HOTS lainnya?"

def grid(ctx, col, alpha):
    ctx.set_source_rgba(*col, alpha); ctx.set_line_width(2)
    for x in range(0, W, 60): ctx.move_to(x, -400); ctx.line_to(x, H + 400)
    for y in range(-420, H + 400, 60): ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()

def background(ctx, C):
    ctx.set_source_rgb(*BG); ctx.paint(); grid(ctx, BLUE, 0.07)
    font(ctx, 32)
    l1, l2 = C.header, "HOTS"
    sz = 32
    while True:
        font(ctx, sz)
        a = ctx.text_extents(l1).x_advance + 52; b = ctx.text_extents(l2).x_advance + 52
        if a + b + 14 < W - 60 or sz < 22: break
        sz -= 2
    x0 = (W - (a + b + 14)) / 2
    pill(ctx, l1, x0 + a/2, 150, sz, BLUE, WHITE, padx=26, pady=16)
    pill(ctx, l2, x0 + a + 14 + b/2, 150, sz, AMBER, NAVY, padx=26, pady=16)
    text(ctx, BRAND, W/2, 230, 28, GREY, False)

def count_of(C):
    return min(15, math.ceil((len(C.qtext.split()) + sum(len(s.split()) for _, s in C.opts)) / (200/60)))

def hook_title(ctx, t, tag, big, punch, sub, punch_col=AMBER):
    ctx.save(); a = pop(ctx, t, 0.1, W/2, 420); pill(ctx, tag, W/2, 420, 40, NAVY, WHITE, alpha=a); ctx.restore()
    font(ctx, 100); sz = 100
    while ctx.text_extents(big).x_advance > W - 100: sz -= 4; font(ctx, sz)
    ctx.save(); a = pop(ctx, t, 0.4, W/2, 570); text(ctx, big, W/2, 590, sz, NAVY, True, 'c', a); ctx.restore()
    font(ctx, 86); ps = 86
    while ctx.text_extents(punch).x_advance > W - 200: ps -= 4; font(ctx, ps)
    ctx.save(); a = pop(ctx, t, 0.7, W/2, 710)
    pill(ctx, punch, W/2, 710, ps, punch_col, WHITE if punch_col == RED else NAVY, padx=40, pady=26, alpha=a, rot=-0.04); ctx.restore()
    p = ease_out(prog(t, 1.2, 0.5))
    para(ctx, sub, W/2, 880 + 30*(1-p), 44, 900, NAVY, False, alpha=p)

def make_soal(C):
    COUNT = count_of(C); CD = 1.8
    def s_soal(ctx, t):
        background(ctx, C)
        p = ease_out(prog(t, 0, 0.4))
        rrect(ctx, 50, 280, W - 100, 440, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill_preserve()
        ctx.set_source_rgba(*BLUE, 0.25*p); ctx.set_line_width(3); ctx.stroke()
        para(ctx, C.qtext, 85, 340, 33, 800, NAVY, False, 1.36, p, 'l')
        for i, (k, s) in enumerate(C.opts):
            y = 740 + i*126
            ctx.save(); a = pop(ctx, t, 0.6 + i*0.15, W/2, y + 56); opt_card(ctx, k, s, y, a); ctx.restore()
        if t > CD:
            rem = clamp(1 - (t - CD)/COUNT)
            cx, cy, r = 960, 330, 56
            ctx.new_path(); ctx.arc(cx, cy, r + 6, 0, 2*math.pi); ctx.set_source_rgb(*BG); ctx.fill()
            ctx.new_path(); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            ctx.new_path(); ctx.set_line_width(12); ctx.set_source_rgb(*RED)
            ctx.arc(cx, cy, r, -math.pi/2, -math.pi/2 + 2*math.pi*rem); ctx.stroke()
            text(ctx, str(max(0, math.ceil(COUNT - (t - CD)))), cx, cy + 21, 56, NAVY)
            text(ctx, "Butuh waktu lebih? Pause dulu!", W/2, 1405, 32, GREY, True, 'c', ease_out(prog(t, CD + 2, 0.5)))
    s_soal.dur = CD + COUNT + 0.4
    s_soal.ev = [(0.6 + i*0.15, 'pop') for i in range(5)] + [(CD + i, 'tick') for i in range(COUNT)]
    return s_soal

def make_cek(C, rows, closing):
    """rows: (k, label, why, ok)"""
    def s_cek(ctx, t):
        background(ctx, C)
        ctx.save(); a = pop(ctx, t, 0.0, W/2, 320); pill(ctx, "CEK SETIAP PILIHAN", W/2, 320, 50, BLUE, WHITE, alpha=a); ctx.restore()
        for i, (k, lab, why, ok) in enumerate(rows):
            y = 420 + i*175; h = 155; st = 0.5 + i*1.6
            good = ok and t > 8.6
            a = ease_out(prog(t, st, 0.3))
            rrect(ctx, 50, y, W - 100, h, 26)
            ctx.set_source_rgba(*((0.88, 0.97, 0.92) if good else WHITE), a); ctx.fill_preserve()
            ctx.set_source_rgba(*(GREEN if good else BLUE), (0.9 if good else 0.25)*a); ctx.set_line_width(5 if good else 3); ctx.stroke()
            ctx.new_path(); ctx.arc(110, y + h/2, 32, 0, 2*math.pi); ctx.set_source_rgba(*(GREEN if good else AMBER), a); ctx.fill()
            text(ctx, k, 110, y + h/2 + 12, 34, WHITE if good else NAVY, True, 'c', a)
            font(ctx, 36); ls = 36
            while ctx.text_extents(lab).x_advance > 740: ls -= 2; font(ctx, ls)
            text(ctx, lab, 165, y + 65, ls, NAVY, True, 'l', a)
            font(ctx, 29); ws = 29
            while ctx.text_extents(why).x_advance > 740: ws -= 1; font(ctx, ws)
            text(ctx, why, 165, y + 115, ws, GREEN if ok else RED, True, 'l', ease_out(prog(t, st + 0.6, 0.3)))
            if t > st + 0.6:
                ctx.save(); pop(ctx, t, st + 0.6, 960, y + h/2, 0.3); (check if ok else cross)(ctx, 960, y + h/2, 34, GREEN if ok else RED); ctx.restore()
        if t > 8.6:
            para(ctx, closing, W/2, 1340, 40, 940, GREEN, True, alpha=ease_out(prog(t, 8.6, 0.4)))
    s_cek.dur = 10.4
    s_cek.ev = [(0.0, 'pop')] + [(0.5 + i*1.6 + 0.6, 'ding' if r[3] else 'buzz') for i, r in enumerate(rows)] + [(8.6, 'tada')]
    return s_cek

def make_jawab(C, box_title, terms=None, body=None):
    ans_text = dict(C.opts)[C.ans]
    def s_jawab(ctx, t):
        background(ctx, C)
        ctx.save(); a = pop(ctx, t, 0.0, W/2, 470, 0.5)
        rrect(ctx, 150, 330, W - 300, 260, 40); ctx.set_source_rgba(*AMBER, a); ctx.fill()
        text(ctx, "JAWABAN:", W/2, 420, 52, NAVY, True, 'c', a); text(ctx, C.ans, W/2, 545, 110, NAVY, True, 'c', a); ctx.restore()
        ctx.save(); a = pop(ctx, t, 0.6, W/2, 760); opt_card(ctx, C.ans, ans_text, 700, a, 'good'); ctx.restore()
        pill(ctx, box_title, W/2, 920, 38, NAVY, WHITE, alpha=ease_out(prog(t, 1.4, 0.4)))
        if terms:
            for i, (a1, b1, col) in enumerate(terms):
                y = 1030 + i*110
                ctx.save(); aa = pop(ctx, t, 2.0 + i*0.5, W/2, y)
                rrect(ctx, 80, y - 45, W - 160, 90, 22); ctx.set_source_rgba(1, 1, 1, aa); ctx.fill_preserve()
                ctx.set_source_rgba(*col, aa); ctx.set_line_width(4); ctx.stroke()
                text(ctx, a1, 110, y + 12, 34, col, True, 'l', aa); text(ctx, b1, W - 110, y + 12, 28, NAVY, False, 'r', aa); ctx.restore()
        if body:
            para(ctx, body, W/2, 1030, 37, 900, NAVY, False, 1.35, ease_out(prog(t, 2.0, 0.4)))
    s_jawab.dur = 7.2
    s_jawab.ev = [(0.0, 'tada'), (0.6, 'pop'), (1.4, 'pop')] + ([(2.0 + i*0.5, 'tick') for i in range(len(terms))] if terms else [])
    return s_jawab

def make_tips(C, title, tips):
    def s_tips(ctx, t):
        background(ctx, C)
        font(ctx, 50); ts = 50
        while ctx.text_extents(title).x_advance > W - 160: ts -= 2; font(ctx, ts)
        ctx.save(); a = pop(ctx, t, 0.0, W/2, 330); pill(ctx, title, W/2, 330, ts, BLUE, WHITE, alpha=a); ctx.restore()
        for i, s in enumerate(tips):
            y = 500 + i*170
            ctx.save(); a = pop(ctx, t, 0.4 + i*0.7, W/2, y)
            rrect(ctx, 50, y - 65, W - 100, 130, 30); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
            ctx.set_source_rgba(*BLUE, 0.3*a); ctx.set_line_width(3); ctx.stroke()
            ctx.new_path(); ctx.arc(125, y, 40, 0, 2*math.pi); ctx.set_source_rgba(*AMBER, a); ctx.fill()
            text(ctx, str(i + 1), 125, y + 16, 44, NAVY, True, 'c', a)
            para(ctx, s, 185, y + 13, 33, 830, NAVY, True, 1.2, a, 'l'); ctx.restore()
        para(ctx, "Simpan & share ke teman seperjuangan!", W/2, 1260, 44, 940, BLUE, True, alpha=ease_out(prog(t, 3.6, 0.4)))
    s_tips.dur = 6.6
    s_tips.ev = [(0.0, 'pop')] + [(0.4 + i*0.7, 'pop') for i in range(len(tips))] + [(3.6, 'tick')]
    return s_tips

def make_cta(C):
    def s_cta(ctx, t):
        ctx.set_source_rgb(*BLUE); ctx.paint(); grid(ctx, (1, 1, 1), 0.06)
        p = ease_out(prog(t, 0.0, 0.5))
        para(ctx, C.cta_q, W/2, 430 + 40*(1-p), 58, 940, WHITE, True, 1.2, p)
        items = ["Prediksi soal sesuai kisi-kisi terbaru", "Latihan soal pendalaman HOTS", "Modul soal + pembahasan", "Modul materi lengkap"]
        for i, s in enumerate(items):
            y = 680 + i*82
            ctx.save(); pop(ctx, t, 0.6 + i*0.3, 170, y); check(ctx, 170, y, 26, GREEN); ctx.restore()
            text(ctx, s, 220, y + 13, 38, WHITE, True, 'l', ease_out(prog(t, 0.6 + i*0.3, 0.3)))
        a = ease_out(prog(t, 1.9, 0.4))
        font(ctx, 42); ps = 42
        while ctx.text_extents(C.paket).x_advance > W - 120: ps -= 2; font(ctx, ps)
        text(ctx, C.paket, W/2, 1060, ps, AMBER, True, 'c', a)
        if C.paket_sub: text(ctx, C.paket_sub, W/2, 1110, 34, AMBER, False, 'c', a)
        ctx.save(); a = pop(ctx, t, 2.3, W/2, 1230, 0.5)
        pill(ctx, "Paket soal lengkap di fungsional.id", W/2, 1230, 50, AMBER, NAVY, padx=46, pady=32, alpha=a, scale=1 + 0.04*math.sin(max(0, t - 2.8)*6))
        ctx.restore()
        para(ctx, "Komen SOAL, kami kirim soal + pembahasan gratis", W/2, 1390, 40, 900, WHITE, False, alpha=ease_out(prog(t, 3.2, 0.4)))
    s_cta.dur = 7.0
    s_cta.ev = [(0.0, 'whoosh')] + [(0.6 + i*0.3, 'tick') for i in range(4)] + [(2.3, 'tada'), (3.2, 'pop')]
    return s_cta

def centered(fn):
    def g(ctx, t):
        ctx.translate(0, DY); fn(ctx, t)
    g.dur, g.ev, g.__name__ = fn.dur, fn.ev, fn.__name__
    return g

def still(fn, t, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); fn(cairo.Context(surf), t); surf.write_to_png(path)

def main(SCENES, workdir, outname):
    mode = sys.argv[1]
    os.chdir(workdir)
    S = [centered(f) for f in SCENES]
    if mode == 'stills':
        os.makedirs('stills', exist_ok=True)
        for fn in S: still(fn, fn.dur - 0.3, f'stills/{fn.__name__}.png')
    elif mode == 'render':
        import subprocess
        os.makedirs('scenes', exist_ok=True)
        with open('scenes/list.txt', 'w') as f:
            for i, fn in enumerate(S):
                render_scene(fn, f'scenes/{i}.mp4'); f.write(f"file '{i}.mp4'\n")
        t0 = 0; out = []
        for fn in S:
            out += [(round(t0 + a, 3), k) for a, k in fn.ev]; t0 += fn.dur
        open('events.txt', 'w').write(repr((out, t0)))
        subprocess.run(['python3', '/home/claude/work/audio.py'], check=True)
        subprocess.run('cd scenes && ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy ../v.mp4', shell=True, check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'v.mp4', '-i', 'music.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', outname], check=True)
