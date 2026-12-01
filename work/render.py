import cairo, math, subprocess, sys, os

W, H, FPS = 1080, 1920, 30
BLUE = (0x3B/255, 0x74/255, 0xD9/255)
AMBER = (0xFC/255, 0xB8/255, 0x2F/255)
NAVY = (0x12/255, 0x1F/255, 0x3D/255)
BG = (0xF3/255, 0xF6/255, 0xFC/255)
WHITE = (1, 1, 1)
RED = (0xE5/255, 0x3E/255, 0x3E/255)
GREEN = (0x1F/255, 0xA9/255, 0x6B/255)
GREY = (0.55, 0.6, 0.7)
FILL = (0xDC/255, 0xE8/255, 0xFB/255)

SHAPES = {
    'A': ([(0,0),(6,0),(6,4),(11,4),(11,8),(16,8),(16,12),(0,12)], 16, 12),
    'B': ([(0,0),(10,0),(10,4),(20,4),(20,8),(0,8)], 20, 8),
    'C': ([(5,0),(11,0),(11,4),(16,4),(16,8),(11,8),(11,12),(5,12),(5,8),(0,8),(0,4),(5,4)], 16, 12),
    'D': ([(0,0),(20,0),(20,8),(0,8)], 20, 8),
    'E': ([(0,0),(16,0),(16,3),(5,3),(5,9),(16,9),(16,12),(0,12)], 16, 12),
}

# ---------- helpers ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, start, dur): return clamp((t - start) / dur)
def ease_out(p): return 1 - (1 - p) ** 3
def ease_io(p): return 3*p*p - 2*p*p*p
def ease_back(p):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (p - 1) ** 3 + c1 * (p - 1) ** 2
def lerp(a, b, p): return a + (b - a) * p

def font(ctx, size, bold=True):
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def text(ctx, s, x, y, size, color=NAVY, bold=True, align='c', alpha=1.0):
    font(ctx, size, bold)
    ext = ctx.text_extents(s)
    if align == 'c': x0 = x - (ext.x_advance) / 2
    elif align == 'r': x0 = x - ext.x_advance
    else: x0 = x
    ctx.set_source_rgba(*color, alpha)
    ctx.move_to(x0, y)
    ctx.show_text(s)
    return ext.x_advance

def wrap(ctx, s, size, maxw, bold=True):
    font(ctx, size, bold)
    lines, cur = [], ''
    for w in s.split(' '):
        tst = (cur + ' ' + w).strip()
        if ctx.text_extents(tst).x_advance > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = tst
    lines.append(cur)
    return lines

def para(ctx, s, x, y, size, maxw, color=NAVY, bold=True, lh=1.25, alpha=1.0, align='c'):
    for i, ln in enumerate(wrap(ctx, s, size, maxw, bold)):
        text(ctx, ln, x, y + i * size * lh, size, color, bold, align, alpha)

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi/2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi/2)
    ctx.arc(x + r, y + h - r, r, math.pi/2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5*math.pi)
    ctx.close_path()

def pill(ctx, s, cx, cy, size, bg, fg, padx=36, pady=20, alpha=1.0, scale=1.0, rot=0.0):
    font(ctx, size)
    tw = ctx.text_extents(s).x_advance
    w, h = tw + 2*padx, size + 2*pady
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(scale, scale)
    rrect(ctx, -w/2, -h/2, w, h, h/2 if h < 120 else 30)
    ctx.set_source_rgba(*bg, alpha); ctx.fill()
    text(ctx, s, 0, size*0.36, size, fg, True, 'c', alpha)
    ctx.restore()
    return w, h

def pop(ctx, t, start, cx, cy, dur=0.45):
    """apply pop-in transform around (cx,cy); returns alpha"""
    p = prog(t, start, dur)
    s = ease_back(p) if p > 0 else 0
    ctx.translate(cx, cy); ctx.scale(max(s, 0.001), max(s, 0.001)); ctx.translate(-cx, -cy)
    return clamp(p * 2.5)

def check(ctx, cx, cy, r, color=GREEN, p=1.0):
    ctx.save()
    ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgb(*color); ctx.fill()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(r*0.22)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [(cx - r*0.45, cy + 0.02*r), (cx - r*0.1, cy + r*0.35), (cx + r*0.48, cy - r*0.32)]
    ctx.move_to(*pts[0])
    if p < 0.5:
        q = p / 0.5
        ctx.line_to(lerp(pts[0][0], pts[1][0], q), lerp(pts[0][1], pts[1][1], q))
    else:
        q = (p - 0.5) / 0.5
        ctx.line_to(*pts[1]); ctx.line_to(lerp(pts[1][0], pts[2][0], q), lerp(pts[1][1], pts[2][1], q))
    ctx.stroke(); ctx.restore()

def cross(ctx, cx, cy, r, color=RED):
    ctx.save()
    ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgb(*color); ctx.fill()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(r*0.22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    d = r*0.38
    ctx.move_to(cx-d, cy-d); ctx.line_to(cx+d, cy+d)
    ctx.move_to(cx+d, cy-d); ctx.line_to(cx-d, cy+d); ctx.stroke(); ctx.restore()

def background(ctx, header=True):
    ctx.set_source_rgb(*BG); ctx.paint()
    ctx.set_source_rgba(*BLUE, 0.07); ctx.set_line_width(2)
    for x in range(0, W, 60):
        ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in range(0, H, 60):
        ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    if header:
        # brand header
        w1, _ = pill(ctx, "TKA MATEMATIKA", 0, 0, 0.01, BG, BG)  # measure dummy (no-op visually)
        font(ctx, 34)
        a = ctx.text_extents("TKA MATEMATIKA").x_advance + 56
        b = ctx.text_extents("TRIK KILAT").x_advance + 56
        x0 = (W - (a + b + 14)) / 2
        pill(ctx, "TKA MATEMATIKA", x0 + a/2, 150, 34, BLUE, WHITE, padx=28, pady=16)
        pill(ctx, "TRIK KILAT", x0 + a + 14 + b/2, 150, 34, AMBER, NAVY, padx=28, pady=16)
        text(ctx, "tka.fungsional.id", W/2, 232, 28, GREY, False)

def shape_path(ctx, pts, ox, oy, s):
    ctx.move_to(ox + pts[0][0]*s, oy + pts[0][1]*s)
    for x, y in pts[1:]:
        ctx.line_to(ox + x*s, oy + y*s)
    ctx.close_path()

def draw_shape(ctx, key, ox, oy, s, lw=6, labels=True, fill=FILL, stroke=BLUE, lsize=None, alpha=1.0):
    pts, w, h = SHAPES[key]
    shape_path(ctx, pts, ox, oy, s)
    ctx.set_source_rgba(*fill, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*stroke, alpha); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_MITER); ctx.stroke()
    if labels:
        ls = lsize or max(26, s * 1.6)
        # width dimension
        yb = oy + h*s + ls*0.9
        ctx.set_source_rgba(*GREY, alpha); ctx.set_line_width(2.5)
        ctx.move_to(ox, yb - ls*0.35); ctx.line_to(ox + w*s, yb - ls*0.35); ctx.stroke()
        for xx in (ox, ox + w*s):
            ctx.move_to(xx, yb - ls*0.6); ctx.line_to(xx, yb - ls*0.1); ctx.stroke()
        text(ctx, f"{w} cm", ox + w*s/2, yb + ls*0.85, ls, NAVY, True, 'c', alpha)
        # height
        xl = ox - ls*0.5
        ctx.set_source_rgba(*GREY, alpha)
        ctx.move_to(xl, oy); ctx.line_to(xl, oy + h*s); ctx.stroke()
        for yy in (oy, oy + h*s):
            ctx.move_to(xl - ls*0.25, yy); ctx.line_to(xl + ls*0.25, yy); ctx.stroke()
        ctx.save(); ctx.translate(xl - ls*0.45, oy + h*s/2); ctx.rotate(-math.pi/2)
        text(ctx, f"{h} cm", 0, 0, ls, NAVY, True, 'c', alpha); ctx.restore()

def seg(ctx, x1, y1, x2, y2, color, lw, alpha=1.0, dash=None):
    ctx.save()
    if dash: ctx.set_dash(dash)
    ctx.set_source_rgba(*color, alpha); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.stroke(); ctx.restore()

def dashed_rect(ctx, x, y, w, h, p, color=AMBER, lw=6):
    """draw rectangle outline progressively (p 0..1)"""
    per = 2*(w + h); L = per * p
    pts = [(x, y), (x+w, y), (x+w, y+h), (x, y+h), (x, y)]
    ctx.save(); ctx.set_dash([22, 14]); ctx.set_source_rgb(*color); ctx.set_line_width(lw)
    ctx.move_to(x, y)
    for i in range(4):
        (ax, ay), (bx, by) = pts[i], pts[i+1]
        d = math.hypot(bx-ax, by-ay)
        if L >= d: ctx.line_to(bx, by); L -= d
        else:
            f = L/d; ctx.line_to(ax + (bx-ax)*f, ay + (by-ay)*f); break
    ctx.stroke(); ctx.restore()

def typed(s, t, start, cps=22):
    n = int(max(0, (t - start)) * cps)
    return s[:n]

EVENTS = []  # (abs_time, kind)

# ---------- scenes ----------
def s_hook(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.1, W/2, 620)
    text(ctx, "JANGAN HITUNG", W/2, 650, 104, NAVY, True, 'c', a); ctx.restore()
    ctx.save(); a = pop(ctx, t, 0.45, W/2, 790)
    pill(ctx, "SATU-SATU!", W/2, 790, 124, AMBER, NAVY, padx=46, pady=26, alpha=a, rot=-0.04); ctx.restore()
    p = ease_out(prog(t, 1.0, 0.5))
    para(ctx, "Trik cepat cari keliling bangun siku-siku. Soal kayak gini sering keluar di TKA!",
         W/2, 980 + 30*(1-p), 46, 860, NAVY, False, alpha=p)
    # preview shape with question marks
    s = 28; ox = (W - 16*s)/2; oy = 1160
    pa = ease_out(prog(t, 1.4, 0.5))
    draw_shape(ctx, 'A', ox, oy, s, labels=False, alpha=pa)
    pts = SHAPES['A'][0]
    for i in range(len(pts)):
        x1, y1 = pts[i]; x2, y2 = pts[(i+1) % len(pts)]
        mx, my = ox + (x1+x2)/2*s, oy + (y1+y2)/2*s
        ctx.save(); a = pop(ctx, t, 1.8 + i*0.12, mx, my, 0.35)
        ctx.arc(mx, my, 26, 0, 2*math.pi); ctx.set_source_rgba(*RED, a); ctx.fill()
        text(ctx, "?", mx, my + 12, 34, WHITE, True, 'c', a); ctx.restore()
s_hook.dur = 5.2
s_hook.ev = [(0.1, 'pop'), (0.45, 'pop'), (1.8, 'tick'), (2.3, 'tick'), (2.8, 'tick')]

GRID = {  # key: (cell cx, cell top)
    'A': (290, 600), 'B': (790, 600), 'C': (290, 900), 'D': (790, 900), 'E': (540, 1190),
}
GS = 14

def draw_grid_shape(ctx, key, a=1.0):
    pts, w, h = SHAPES[key]
    cx, top = GRID[key]
    ox = cx - w*GS/2 + 14; oy = top + (170 - h*GS)/2
    text(ctx, key + ".", ox - 100, oy + h*GS/2 + 16, 44, BLUE, True, 'c', a)
    draw_shape(ctx, key, ox, oy, GS, lw=4, lsize=24, alpha=a)

def question_card(ctx, t, a=1.0, timer=True):
    rrect(ctx, 50, 290, W-100, 250, 28)
    ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
    ctx.set_source_rgba(*BLUE, 0.25*a); ctx.set_line_width(3); ctx.stroke()
    para(ctx, "Manakah bangun datar yang kelilingnya BUKAN 56 cm?", 90, 370, 46, 760 if timer else 880, NAVY, True, 1.2, a, 'l')
    text(ctx, "(Semua sudut siku-siku)", 90, 505, 32, GREY, False, 'l', a)

def s_soal(ctx, t):
    background(ctx)
    p = ease_out(prog(t, 0, 0.4))
    ctx.save(); ctx.translate(0, -60*(1-p)); question_card(ctx, t, p); ctx.restore()
    for i, k in enumerate('ABCDE'):
        cx, top = GRID[k]
        ctx.save(); a = pop(ctx, t, 0.5 + i*0.25, cx, top + 120); draw_grid_shape(ctx, k, a); ctx.restore()
    # countdown ring
    if t > 4.6:
        rem = clamp(1 - (t - 4.6)/3.0)
        cx, cy, r = 930, 415, 62
        ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgb(*BG); ctx.fill()
        ctx.set_line_width(12); ctx.set_source_rgb(*AMBER)
        ctx.arc(cx, cy, r, -math.pi/2, -math.pi/2 + 2*math.pi*rem); ctx.stroke()
        n = max(0, math.ceil(3 - (t - 4.6)))
        text(ctx, str(n), cx, cy + 22, 64, NAVY)
        text(ctx, "Coba jawab!", cx, cy + r + 38, 26, GREY, True)
s_soal.dur = 7.9
s_soal.ev = [(0.5 + i*0.25, 'pop') for i in range(5)] + [(4.6 + i, 'tick') for i in range(3)]

def s_trik(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.1, W/2, 330)
    pill(ctx, "TRIK: GESER SISI KE LUAR", W/2, 330, 52, BLUE, WHITE, alpha=a); ctx.restore()
    s = 40; ox, oy = (W - 16*s)/2 + 20, 470
    draw_shape(ctx, 'A', ox, oy, s, lw=7, lsize=40)
    X = lambda v: ox + v*s; Y = lambda v: oy + v*s
    # highlight inner edges & move them
    hi = clamp((t - 1.0) / 0.4)
    m = ease_io(prog(t, 2.0, 1.6))
    pulse = 0.6 + 0.4*math.sin(t*10) if t < 2.0 else 1
    if hi > 0:
        c = AMBER
        lw = 12
        # horizontal edges -> y=0
        seg(ctx, X(6), Y(lerp(4, 0, m)), X(11), Y(lerp(4, 0, m)), c, lw, hi*pulse)
        seg(ctx, X(11), Y(lerp(8, 0, m)), X(16), Y(lerp(8, 0, m)), c, lw, hi*pulse)
        # vertical edges -> x=16
        seg(ctx, X(lerp(6, 16, m)), Y(0), X(lerp(6, 16, m)), Y(4), (1.0, 0.55, 0.1), lw, hi*pulse)
        seg(ctx, X(lerp(11, 16, m)), Y(4), X(lerp(11, 16, m)), Y(8), (1.0, 0.55, 0.1), lw, hi*pulse)
    if t > 3.6:
        dashed_rect(ctx, X(0), Y(0), 16*s, 12*s, ease_out(prog(t, 3.6, 0.8)), NAVY, 5)
    # captions
    cap_y = 1150
    if t < 3.6:
        a = ease_out(prog(t, 0.9, 0.4))
        para(ctx, "Sisi-sisi 'tangga' di pojok...", W/2, cap_y, 50, 900, NAVY, True, alpha=a)
        a2 = ease_out(prog(t, 2.0, 0.4))
        para(ctx, "geser keluar!", W/2, cap_y + 70, 58, 900, (0.9, 0.5, 0.0), True, alpha=a2)
    else:
        a = ease_out(prog(t, 3.8, 0.4))
        para(ctx, "Jadi persegi panjang 16 × 12", W/2, cap_y, 50, 900, NAVY, True, alpha=a)
    if t > 7.4:
        ctx.save(); a = pop(ctx, t, 7.4, W/2, 1290)
        rrect(ctx, 120, 1225, W-240, 150, 30); ctx.set_source_rgba(*NAVY, a); ctx.fill()
        f = "K = 2 × (16 + 12)" if t < 9.9 else "K = 2 × 28 = 56 cm"
        text(ctx, f, W/2 - (30 if t >= 9.9 else 0), 1320, 62, WHITE, True, 'c', a)
        if t >= 9.9:
            check(ctx, W - 175, 1300, 40, GREEN, ease_out(prog(t, 9.9, 0.4)))
        ctx.restore()
    if t > 11.0:
        a = ease_out(prog(t, 11.0, 0.4))
        para(ctx, "Nggak perlu cari panjang tiap sisi!", W/2, 1455, 40, 900, BLUE, True, alpha=a)
s_trik.dur = 12.6
s_trik.ev = [(0.1, 'pop'), (2.0, 'whoosh'), (3.6, 'pop'), (7.4, 'pop'), (9.9, 'ding')]

ROWS = [('B', 430, "2 × (20 + 8)", 0.4, 1.7, 4.3), ('C', 760, "2 × (16 + 12)", 5.0, 5.6, 6.6), ('D', 1090, "2 × (20 + 8)", 7.5, 8.0, 9.0)]
def s_cek(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 330)
    pill(ctx, "CEK YANG LAIN, CARANYA SAMA", W/2, 330, 46, BLUE, WHITE, alpha=a); ctx.restore()
    s = 21
    for i, (k, top, f, st, fat, rat) in enumerate(ROWS):
        pts, w, h = SHAPES[k]
        ox = 160 + (20 - w)*s/2; oy = top + (270 - h*s)/2 - 15
        ctx.save(); a = pop(ctx, t, st, ox + w*s/2, oy + h*s/2)
        text(ctx, k + ".", 55, oy + h*s/2 + 16, 46, BLUE, True, 'c', a)
        draw_shape(ctx, k, ox, oy, s, lw=5, lsize=26, alpha=a)
        ctx.restore()
        if t > st + 0.5:
            dashed_rect(ctx, ox, oy, w*s, h*s, ease_out(prog(t, st + 0.5, 0.7)), AMBER, 5)
        fx = 790
        a = ease_out(prog(t, fat, 0.3))
        text(ctx, f, fx, top + 120, 48, NAVY, True, 'c', a)
        a2 = ease_out(prog(t, rat, 0.3))
        text(ctx, "= 56 cm", fx - 30, top + 190, 52, GREEN, True, 'c', a2)
        if t > rat:
            check(ctx, fx + 140, top + 172, 30, GREEN, ease_out(prog(t, rat, 0.4)))
    if t > 10.1:
        a = ease_out(prog(t, 10.1, 0.4))
        para(ctx, "A, B, C, D semua 56 cm. Terus E?", W/2, 1450, 42, 940, (0.9, 0.5, 0.0), True, alpha=a)
s_cek.dur = 12.4
s_cek.ev = [(0.0, 'pop')] + [e for r in ROWS for e in [(r[3], 'pop'), (r[5], 'ding')]] + [(10.1, 'tick')]

def s_jebakan(ctx, t):
    background(ctx)
    shake = math.sin(t*60) * 10 * clamp(1 - t/0.6)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 330)
    pill(ctx, "AWAS JEBAKAN!", W/2 + shake, 330, 60, RED, WHITE, alpha=a); ctx.restore()
    s = 40; ox, oy = (W - 16*s)/2 + 20, 470
    X = lambda v: ox + v*s; Y = lambda v: oy + v*s
    draw_shape(ctx, 'E', ox, oy, s, lw=7, lsize=40)
    m = ease_io(prog(t, 1.2, 1.2))
    if t > 0.8:
        seg(ctx, X(lerp(5, 16, m)), Y(3), X(lerp(5, 16, m)), Y(9), (1.0, 0.55, 0.1), 12)
    if t > 2.6:
        dashed_rect(ctx, X(0), Y(0), 16*s, 12*s, ease_out(prog(t, 2.6, 0.7)), NAVY, 5)
    if t > 3.6:
        fl = 0.55 + 0.45*math.sin((t-3.6)*12)
        seg(ctx, X(5), Y(3), X(16), Y(3), RED, 14, fl)
        seg(ctx, X(5), Y(9), X(16), Y(9), RED, 14, fl)
        for yy in (3, 9):
            ctx.save(); a = pop(ctx, t, 3.7, X(10.5), Y(yy) + (-38 if yy == 3 else 42), 0.35)
            pill(ctx, "SISA!", X(10.5), Y(yy) + (-38 if yy == 3 else 42), 30, RED, WHITE, padx=18, pady=10, alpha=a)
            ctx.restore()
    cap_y = 1150
    if t < 3.6:
        a = ease_out(prog(t, 0.7, 0.4))
        para(ctx, "Lekukannya MASUK di tengah sisi...", W/2, cap_y, 48, 940, NAVY, True, alpha=a)
    elif t < 10.4:
        a = ease_out(prog(t, 3.7, 0.4))
        para(ctx, "2 sisi merah ini nggak bisa digeser keluar", W/2, cap_y, 46, 920, RED, True, alpha=a)
    if 6.9 < t < 10.4:
        ctx.save(); a = pop(ctx, t, 6.9, W/2, 1310)
        rrect(ctx, 90, 1245, W-180, 140, 30); ctx.set_source_rgba(*NAVY, a); ctx.fill()
        text(ctx, "K = 56 + 2 × lekukan", W/2, 1305, 52, WHITE, True, 'c', a)
        text(ctx, "pasti LEBIH dari 56 cm", W/2, 1360, 36, AMBER, True, 'c', a)
        ctx.restore()
    if t >= 10.4:
        ctx.save(); a = pop(ctx, t, 10.4, W/2, 1260, 0.5)
        rrect(ctx, 150, 1150, W-300, 220, 40); ctx.set_source_rgba(*AMBER, a); ctx.fill()
        text(ctx, "JAWABAN:", W/2, 1230, 50, NAVY, True, 'c', a)
        text(ctx, "E", W/2, 1340, 110, NAVY, True, 'c', a)
        ctx.restore()
s_jebakan.dur = 13.5
s_jebakan.ev = [(0.0, 'buzz'), (1.2, 'whoosh'), (3.6, 'buzz'), (6.9, 'pop'), (10.4, 'tada')]

def s_rangkum(ctx, t):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.0, W/2, 330)
    pill(ctx, "INGAT RUMUSNYA", W/2, 330, 56, BLUE, WHITE, alpha=a); ctx.restore()
    cards = [(0.4, 450, GREEN, True, 'A', "Lekukan di POJOK", "K = 2 × (p + l)"),
             (5.9, 880, RED, False, 'E', "Lekukan MASUK ke dalam", "Keliling jadi LEBIH")]
    for st, top, col, ok, k, l1, l2 in cards:
        ctx.save(); a = pop(ctx, t, st, W/2, top + 180)
        rrect(ctx, 60, top, W-120, 370, 34); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
        ctx.set_source_rgba(*col, a); ctx.set_line_width(6); ctx.stroke()
        draw_shape(ctx, k, 110, top + 95, 12, lw=4, labels=False, alpha=a)
        (check if ok else cross)(ctx, 400, top + 95, 34, col) if a > 0.5 else None
        text(ctx, l1, 460, top + 140, 40, NAVY, True, 'l', a)
        text(ctx, l2, 470, top + 220, 50, col, True, 'l', a)
        ctx.restore()
    if t > 9.6:
        a = ease_out(prog(t, 9.6, 0.4))
        para(ctx, "Simpan video ini biar nggak lupa!", W/2, 1380, 44, 940, BLUE, True, alpha=a)
s_rangkum.dur = 11.0
s_rangkum.ev = [(0.0, 'pop'), (0.4, 'ding'), (5.9, 'buzz'), (9.6, 'tick')]

def s_cta(ctx, t):
    ctx.set_source_rgb(*BLUE); ctx.paint()
    ctx.set_source_rgba(1, 1, 1, 0.06); ctx.set_line_width(2)
    for x in range(0, W, 60): ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in range(0, H, 60): ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    p = ease_out(prog(t, 0.0, 0.5))
    para(ctx, "Mau latihan soal TKA lainnya + trik kilatnya?", W/2, 620 + 40*(1-p), 66, 900, WHITE, True, alpha=p)
    ctx.save(); a = pop(ctx, t, 0.7, W/2, 960, 0.5)
    sc = 1 + 0.04*math.sin(max(0, t-1.3)*6)
    pill(ctx, "tka.fungsional.id", W/2, 960, 70, AMBER, NAVY, padx=56, pady=34, alpha=a, scale=sc)
    ctx.restore()
    a = ease_out(prog(t, 1.4, 0.4))
    para(ctx, "Tryout simulasi TKA + pembahasan lengkap", W/2, 1130, 40, 900, WHITE, False, alpha=a)
    a = ease_out(prog(t, 5.8, 0.4))
    para(ctx, "Follow buat trik berikutnya!", W/2, 1300, 50, 900, AMBER, True, alpha=a)
s_cta.dur = 8.6
s_cta.ev = [(0.0, 'whoosh'), (0.7, 'tada'), (5.8, 'pop')]

SCENES = [s_hook, s_soal, s_trik, s_cek, s_jebakan, s_rangkum, s_cta]

def render_scene(fn, path):
    n = int(round(fn.dur * FPS))
    tmp = path[:-4] + ".tmp.mp4"
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}',
           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast',
           '-pix_fmt', 'yuv420p', tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for i in range(n):
        ctx = cairo.Context(surf)
        fn(ctx, i / FPS)
        surf.flush()
        pr.stdin.write(bytes(surf.get_data()))
    pr.stdin.close()
    if pr.wait() == 0:
        os.replace(tmp, path)

def still(fn, t, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fn(cairo.Context(surf), t); surf.write_to_png(path)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        os.makedirs('stills', exist_ok=True)
        for fn, t in [(s_hook, 3.5), (s_soal, 4.5), (s_trik, 4.0), (s_trik, 8.0), (s_cek, 9.0),
                      (s_jebakan, 6.0), (s_jebakan, 9.0), (s_rangkum, 5), (s_cta, 4)]:
            still(fn, t, f'stills/{fn.__name__}_{t}.png')
    elif mode == 'render':
        os.makedirs('scenes', exist_ok=True)
        with open('scenes/list.txt', 'w') as f:
            for i, fn in enumerate(SCENES):
                p = f'scenes/{i}.mp4'
                render_scene(fn, p)
                f.write(f"file '{i}.mp4'\n")
    elif mode == 'events':
        t0 = 0; out = []
        for fn in SCENES:
            out += [(round(t0 + a, 3), k) for a, k in fn.ev]
            t0 += fn.dur
        print(repr((out, t0)))
