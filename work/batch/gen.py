# -*- coding: utf-8 -*-
import sys, subprocess, os
sys.path.insert(0, '/home/claude/work/tmpl'); sys.path.insert(0, '/home/claude/work/batch')
name = sys.argv[2]
from tmpl import *
from cfgs import V, CTA
import tmpl
P = V[name]
AUD = '/home/claude/work/batch/aud'
def dur_of(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
DA, DB, DC = [dur_of(f'{AUD}/{name}_{k}.mp3') for k in 'ABC']
OFF = 0.3
COL = dict(BLUE=BLUE, PINK=PINK, GREEN=GREEN, RED=RED, AMBER=AMBER)


# ---------- FIGURAL: spec = (bentuk, warna, rotasi_derajat, jumlah[, isi=True]) atau None untuk "?" ----------
COL2 = dict(COL, NAVY=NAVY, GREY=GREY)
def _shape(ctx, name, r):
    if name == 'circle': ctx.new_path(); ctx.arc(0, 0, r, 0, 2*math.pi)
    elif name == 'square': ctx.new_path(); ctx.rectangle(-r*0.85, -r*0.85, r*1.7, r*1.7)
    elif name == 'tri':
        ctx.new_path(); ctx.move_to(0, -r); ctx.line_to(r*0.95, r*0.8); ctx.line_to(-r*0.95, r*0.8); ctx.close_path()
    elif name == 'diamond':
        ctx.new_path(); ctx.move_to(0, -r); ctx.line_to(r*0.8, 0); ctx.line_to(0, r); ctx.line_to(-r*0.8, 0); ctx.close_path()
    elif name == 'plus':
        a = r*0.32; ctx.new_path()
        for p in [(-a,-r),(a,-r),(a,-a),(r,-a),(r,a),(a,a),(a,r),(-a,r),(-a,a),(-r,a),(-r,-a),(-a,-a)]: ctx.line_to(*p)
        ctx.close_path()
    elif name == 'star':
        ctx.new_path()
        for i in range(10):
            ang = -math.pi/2 + i*math.pi/5; rr = r if i % 2 == 0 else r*0.45; ctx.line_to(rr*math.cos(ang), rr*math.sin(ang))
        ctx.close_path()
    elif name == 'arrow':
        ctx.new_path()
        for p in [(0,-r),(r*0.8,0),(r*0.3,0),(r*0.3,r),(-r*0.3,r),(-r*0.3,0),(-r*0.8,0)]: ctx.line_to(*p)
        ctx.close_path()
def draw_fig(ctx, spec, cx, cy, size):
    """gambar satu sel figur berukuran size x size berpusat di (cx, cy)"""
    if spec is None:
        text(ctx, "?", cx, cy + size*0.3, int(size*0.8), AMBER, True, 'c'); return
    name, col, rot, n = spec[:4]; fill = spec[4] if len(spec) > 4 else True
    r = size*0.30 if n == 1 else size*0.19 if n == 2 else size*0.135
    gap = r*2.3
    for i in range(n):
        x = cx + (i - (n-1)/2)*gap
        ctx.save(); ctx.translate(x, cy); ctx.rotate(math.radians(rot)); _shape(ctx, name, r)
        if fill: ctx.set_source_rgb(*COL2[col]); ctx.fill()
        else: ctx.set_source_rgb(*COL2[col]); ctx.set_line_width(max(4, size*0.045)); ctx.stroke()
        ctx.restore()
FIG = P.get('fig')
def fig_question(ctx, p):
    rrect(ctx, 50, 280, W - 100, 540, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill_preserve()
    ctx.set_source_rgba(*BLUE, 0.25*p); ctx.set_line_width(3); ctx.stroke()
    para(ctx, P['qtext'], 85, 335, 33, 640, NAVY, False, 1.3, p, 'l')
    cells = FIG['cells']; n = len(cells) + 1
    if FIG['kind'] == 'matrix':
        cs = 112
        for i in range(9):
            r_, c_ = divmod(i, 3); x = W/2 + (c_-1)*(cs+14); y = 462 + r_*(cs+14)
            rrect(ctx, x - cs/2, y - cs/2, cs, cs, 14); ctx.set_source_rgba(0.95, 0.96, 0.99, p); ctx.fill()
            draw_fig(ctx, cells[i] if i < 8 else None, x, y, cs)
    else:
        cs = 150 if n <= 5 else 125
        for i in range(n):
            x = W/2 + (i - (n-1)/2)*(cs+12); y = 590
            rrect(ctx, x - cs/2, y - cs/2, cs, cs, 16); ctx.set_source_rgba(0.95, 0.96, 0.99, p); ctx.fill()
            draw_fig(ctx, cells[i] if i < n-1 else None, x, y, cs)
def fig_opts(ctx, t, base=0.6, step=0.3):
    k = len(FIG['opts']); cw = (W - 100 - (k-1)*12)/k
    for i, spec in enumerate(FIG['opts']):
        x = 50 + cw/2 + i*(cw + 12); y = 850
        ctx.save(); a = pop(ctx, t, base + i*step, x, y + 110)
        rrect(ctx, x - cw/2, y, cw, 220, 22); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
        ctx.set_source_rgba(*BLUE, 0.3*a); ctx.set_line_width(3); ctx.stroke()
        draw_fig(ctx, spec, x, y + 85, cw*0.8)
        ctx.new_path(); ctx.arc(x, y + 180, 26, 0, 2*math.pi); ctx.set_source_rgba(*AMBER, a); ctx.fill()
        text(ctx, "ABCDE"[i], x, y + 190, 30, NAVY, True, 'c', a); ctx.restore()

class C(Cfg):
    header = P['header']; qtext = P['qtext']; opts = P['opts']; ans = P['ans']; paket = P['paket']; cta_q = P['cta_q']

def starts(sents, dur, lead=0.2):
    tot = sum(len(s) for s in sents); cum = 0; out = []
    for s in sents:
        out.append(lead + cum/tot*(dur - lead - 0.3)); cum += len(s)
    return out

# ---------- HOOK (semua terlihat sebelum t=1.0) ----------
tag, big, punch, sub, chips = P['hook']
def s_hook(ctx, t):
    background(ctx, C)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 420, 0.3); pill(ctx, tag, W/2, 420, 40, NAVY, WHITE, alpha=a); ctx.restore()
    font(ctx, 100); sz = 100
    while ctx.text_extents(big).x_advance > W - 100: sz -= 4; font(ctx, sz)
    ctx.save(); a = pop(ctx, t, 0.1, W/2, 570, 0.3); text(ctx, big, W/2, 590, sz, NAVY, True, 'c', a); ctx.restore()
    font(ctx, 86); ps = 86
    while ctx.text_extents(punch).x_advance > W - 200: ps -= 4; font(ctx, ps)
    ctx.save(); a = pop(ctx, t, 0.2, W/2, 710, 0.3)
    pill(ctx, punch, W/2, 710, ps, AMBER, NAVY, padx=40, pady=26, alpha=a, rot=-0.04); ctx.restore()
    p = ease_out(prog(t, 0.3, 0.3)); para(ctx, sub, W/2, 880 + 30*(1-p), 44, 900, NAVY, False, alpha=p)
    n = len(chips); cw = min(260, (W - 100)//n - 16); gap = cw + 16
    for i, (lab, sl, cn) in enumerate(chips):
        x = W/2 + (i - (n-1)/2)*gap; col = COL[cn]
        ctx.save(); a = pop(ctx, t, 0.4 + i*0.1, x, 1230, 0.3)
        rrect(ctx, x - cw/2, 1150, cw, 160, 28); ctx.set_source_rgba(*col, a); ctx.fill()
        fg = NAVY if cn == 'AMBER' else WHITE
        font(ctx, 38); fs = 38
        while ctx.text_extents(lab).x_advance > cw - 20: fs -= 2; font(ctx, fs)
        text(ctx, lab, x, 1225 if sl else 1245, fs, fg, True, 'c', a)
        if sl:
            font(ctx, 28, False); s2 = 28
            while ctx.text_extents(sl).x_advance > cw - 20: s2 -= 2; font(ctx, s2)
            text(ctx, sl, x, 1275, s2, fg, False, 'c', a)
        ctx.restore()
LA, LB = len(P['n_hook']), len(P['n_soal'])
HOOK_N = DA * LA/(LA+LB)
s_hook.dur = OFF + HOOK_N + 0.2
s_hook.ev = [(0.0, 'pop'), (0.1, 'pop'), (0.2, 'pop')] + [(0.4 + i*0.1, 'pop') for i in range(len(chips))]

# ---------- SOAL + COUNTDOWN ----------
CD0 = DA - HOOK_N + 0.3; COUNT = 15
def s_soal(ctx, t):
    background(ctx, C)
    p = ease_out(prog(t, 0, 0.4))
    if FIG:
        fig_question(ctx, p); fig_opts(ctx, t)
    else:
        rrect(ctx, 50, 280, W - 100, 440, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill_preserve()
        ctx.set_source_rgba(*BLUE, 0.25*p); ctx.set_line_width(3); ctx.stroke()
        para(ctx, C.qtext, 85, 340, 33, 800, NAVY, False, 1.36, p, 'l')
        for i, (k, s) in enumerate(C.opts):
            y = 740 + i*126
            ctx.save(); a = pop(ctx, t, 0.6 + i*0.3, W/2, y + 56); opt_card(ctx, k, s, y, a); ctx.restore()
    if t > CD0:
        rem = clamp(1 - (t - CD0)/COUNT)
        cx, cy, r = 960, 330, 56
        ctx.new_path(); ctx.arc(cx, cy, r + 6, 0, 2*math.pi); ctx.set_source_rgb(*BG); ctx.fill()
        ctx.new_path(); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.new_path(); ctx.set_line_width(12); ctx.set_source_rgb(*RED)
        ctx.arc(cx, cy, r, -math.pi/2, -math.pi/2 + 2*math.pi*rem); ctx.stroke()
        text(ctx, str(max(0, math.ceil(COUNT - (t - CD0)))), cx, cy + 21, 56, NAVY)
        text(ctx, "Butuh waktu lebih? Pause dulu!", W/2, 1405, 32, GREY, True, 'c', ease_out(prog(t, CD0 + 2, 0.5)))
s_soal.dur = CD0 + COUNT + 0.4
s_soal.ev = [(0.6 + i*0.3, 'pop') for i in range(5)] + [(CD0 + i, 'tick') for i in range(COUNT)]

# ---------- BAHAS ----------
items = P['items']
SB = [P['intro']] + [it[4] for it in items] + [P['n_ans']]
TB = [x + OFF for x in starts(SB, DB)]
def fit_row(ctx, s, avail):
    for sz in range(32, 23, -2):
        font(ctx, sz)
        if ctx.text_extents(s).x_advance <= avail: return sz, [s]
    return 26, wrap(ctx, s, 26, avail)
ROW0, RH = 410, 118
def s_bahas(ctx, t):
    background(ctx, C)
    ctx.save(); a = pop(ctx, t, TB[0], W/2, 320); pill(ctx, P['bahas_title'], W/2, 320, 44, NAVY, WHITE, alpha=a); ctx.restore()
    for i, (badge, txt, kind, tg, _) in enumerate(items):
        st = TB[1 + i]
        if t < st: continue
        y = ROW0 + i*RH
        ctx.save(); a = pop(ctx, t, st, W/2, y + 48, 0.35)
        if kind == 'x': fill, edge, bc = (1, 0.94, 0.94), RED, RED
        elif kind == 'v': fill, edge, bc = (0.88, 0.97, 0.92), GREEN, GREEN
        elif kind == 'k': fill, edge, bc = (1, 0.97, 0.86), AMBER, AMBER
        else: fill, edge, bc = (1, 1, 1), BLUE, BLUE
        rrect(ctx, 50, y, W - 100, 100, 24); ctx.set_source_rgba(*fill, a); ctx.fill_preserve()
        ctx.set_source_rgba(*edge, 0.8*a); ctx.set_line_width(4); ctx.stroke()
        ctx.new_path(); ctx.arc(115, y + 50, 34, 0, 2*math.pi); ctx.set_source_rgba(*bc, a); ctx.fill()
        bs = 30 if len(badge) <= 1 else 24
        text(ctx, badge, 115, y + 50 + bs*0.36, bs, NAVY if kind == 'k' else WHITE, True, 'c', a)
        right = 170 if not tg else 170 + 0
        avail = W - 50 - 24 - 175 - (150 if tg else 0) - (70 if kind in 'xv' and not tg else 0)
        if tg: avail = W - 50 - 24 - 175 - 190
        elif kind in 'xv': avail = W - 50 - 24 - 175 - 80
        sz, lines = fit_row(ctx, txt, avail)
        if len(lines) == 1: text(ctx, lines[0], 175, y + 50 + sz*0.36, sz, NAVY, True, 'l', a)
        else:
            for j, ln in enumerate(lines[:2]): text(ctx, ln, 175, y + 44 + j*30 - (len(lines)-1)*6 + 8*0, sz, NAVY, True, 'l', a)
        if tg:
            scol = {'1': RED, '2': PINK, '3': BLUE, '4': GREEN, '5': AMBER}[tg[-1]]
            pill(ctx, tg, W - 50 - 24 - 80, y + 50, 28, scol, NAVY if tg[-1] == '5' else WHITE, padx=18, pady=10, alpha=a)
        elif kind == 'x': cross(ctx, W - 50 - 24 - 28, y + 50, 24, RED)
        elif kind == 'v': check(ctx, W - 50 - 24 - 28, y + 50, 24, GREEN)
        ctx.restore()
    if t > TB[-1]:
        ctx.save(); a = pop(ctx, t, TB[-1], W/2, 1380, 0.5)
        rrect(ctx, 100, 1300, W - 200, 130, 36); ctx.set_source_rgba(*GREEN, a); ctx.fill()
        txt = P['ans_text']; font(ctx, 62); fs = 62
        while ctx.text_extents(txt).x_advance > W - (480 if FIG else 280): fs -= 2; font(ctx, fs)
        text(ctx, txt, W/2 - (110 if FIG else 0), 1300 + 65 + fs*0.36, fs, WHITE, True, 'c', a)
        if FIG:
            rrect(ctx, W - 100 - 150, 1315, 130, 100, 18); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
            draw_fig(ctx, FIG['opts']["ABCDE".index(P['ans'])], W - 100 - 85, 1365, 96)
        ctx.restore()
s_bahas.dur = DB + OFF + 0.8
s_bahas.ev = [(TB[0], 'pop')] + [(TB[1 + i], 'buzz' if it[2] == 'x' else ('ding' if it[2] in 'kv' else 'pop')) for i, it in enumerate(items)] + [(TB[-1], 'tada')]

# ---------- TRIK + CTA (satu audio C) ----------
ST = P['n_trik']
LT = sum(len(s) for s in ST); LC = len(CTA)
TRIK_N = DC * LT/(LT + LC)
TT = [x + OFF for x in starts(ST, TRIK_N, 0.1)]
trik = P['trik']
def s_trik(ctx, t):
    background(ctx, C)
    ctx.save(); a = pop(ctx, t, TT[0], W/2, 330); pill(ctx, "TRIK CEPAT", W/2, 330, 54, AMBER, NAVY, padx=44, pady=24, alpha=a); ctx.restore()
    n = len(trik); h = 250 if n <= 2 else 215; gap = 30
    for i, (txt, _) in enumerate(trik):
        st = TT[1 + i]
        if t < st: continue
        y = 440 + i*(h + gap)
        ctx.save(); a = pop(ctx, t, st, W/2, y + h/2)
        rrect(ctx, 60, y, W - 120, h, 30); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
        ctx.set_source_rgba(*AMBER, a); ctx.set_line_width(5); ctx.stroke()
        ctx.new_path(); ctx.arc(130, y + h/2, 38, 0, 2*math.pi); ctx.set_source_rgba(*AMBER, a); ctx.fill()
        text(ctx, str(i + 1), 130, y + h/2 + 15, 42, NAVY, True, 'c', a)
        lines = wrap(ctx, txt, 36, 760, True)
        y0 = y + h/2 - (len(lines)-1)*22 + 12
        for j, ln in enumerate(lines): text(ctx, ln, 200, y0 + j*44, 36, NAVY, True, 'l', a)
        ctx.restore()
    if t > TT[-1]:
        yb = 440 + len(trik)*(h + gap) + 20
        ctx.save(); a = pop(ctx, t, TT[-1], W/2, yb + 75, 0.5)
        rrect(ctx, 150, yb, W - 300, 150, 36); ctx.set_source_rgba(*GREEN, a); ctx.fill()
        text(ctx, f"JAWABAN: {P['ans']}", W/2, yb + 95, 62, WHITE, True, 'c', a); ctx.restore()
s_trik.dur = TRIK_N + OFF + 0.2
s_trik.ev = [(TT[0], 'ding')] + [(TT[1 + i], 'pop') for i in range(len(trik))] + [(TT[-1], 'tada')]

s_cta = make_cta(C)
s_cta.dur = DC - TRIK_N + 0.8
s_cta.ev = [(0.0, 'whoosh')] + [(0.6 + i*0.3, 'tick') for i in range(4)] + [(2.3, 'tada')]

SCENES = [s_hook, s_soal, s_bahas, s_trik, s_cta]
for i, f in enumerate(SCENES): f.__name__ = f"s{i}"

if __name__ == '__main__':
    wd = f'/home/claude/work/batch/{name}'; os.makedirs(wd, exist_ok=True)
    mode = sys.argv[1]
    if mode == 'mix':
        os.chdir(wd)
        t0 = 0; starts_ = []
        for f in SCENES: starts_.append(t0); t0 += f.dur
        # audio A mulai di hook, B di bahas, C di trik
        offs = [starts_[0] + OFF, starts_[2] + OFF, starts_[3] + OFF]
        fc = ""
        for i, o in enumerate(offs): fc += f"[{i+1}:a]adelay={int(o*1000)}|{int(o*1000)},volume=1.6[v{i}];"
        fc += "[0:a]volume=0.55[m];[m][v0][v1][v2]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.95[a]"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'v_music.mp4', '-i', f'{AUD}/{name}_A.mp3', '-i', f'{AUD}/{name}_B.mp3', '-i', f'{AUD}/{name}_C.mp3',
                        '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', f'{name}.mp4'], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1.5', '-i', f'{name}.mp4', '-frames:v', '1', '-q:v', '2', 'thumb.jpg'], check=True)
        print(name, 'total', round(t0, 1), 's')
    else:
        sys.argv = [sys.argv[0], mode]
        tmpl.main(SCENES, wd, 'v_music.mp4')
