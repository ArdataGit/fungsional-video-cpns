import cairo, math, subprocess, sys, os, json

W, H, FPS = 1080, 1920, 30
BLUE = (0x3B/255, 0x74/255, 0xD9/255)
AMBER = (0xFC/255, 0xB8/255, 0x2F/255)
NAVY = (0x12/255, 0x1F/255, 0x3D/255)
BG = (0xF3/255, 0xF6/255, 0xFC/255)
WHITE = (1, 1, 1)
GREEN = (0x1F/255, 0xA9/255, 0x6B/255)
RED = (0xE5/255, 0x3E/255, 0x3E/255)
GREY = (0.45, 0.5, 0.6)
FILL = (0xDC/255, 0xE8/255, 0xFB/255)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, s, d): return clamp((t - s) / d)
def ease_out(p): return 1 - (1 - p) ** 3
def ease_back(p):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (p - 1) ** 3 + c1 * (p - 1) ** 2

def font(ctx, size, bold=True):
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def text(ctx, s, x, y, size, color=NAVY, bold=True, align='c', alpha=1.0):
    font(ctx, size, bold)
    adv = ctx.text_extents(s).x_advance
    x0 = x - adv/2 if align == 'c' else (x - adv if align == 'r' else x)
    ctx.set_source_rgba(*color, alpha); ctx.move_to(x0, y); ctx.show_text(s)
    return adv

def wrap(ctx, s, size, maxw, bold=True):
    font(ctx, size, bold); lines, cur = [], ''
    for w in s.split(' '):
        tst = (cur + ' ' + w).strip()
        if ctx.text_extents(tst).x_advance > maxw and cur: lines.append(cur); cur = w
        else: cur = tst
    lines.append(cur); return lines

def para(ctx, s, x, y, size, maxw, color=NAVY, bold=True, lh=1.3, alpha=1.0, align='c'):
    ls = wrap(ctx, s, size, maxw, bold)
    for i, ln in enumerate(ls): text(ctx, ln, x, y + i*size*lh, size, color, bold, align, alpha)
    return len(ls)

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    ctx.close_path()

def pill(ctx, s, cx, cy, size, bg, fg, padx=36, pady=20, alpha=1.0, rot=0.0):
    font(ctx, size); tw = ctx.text_extents(s).x_advance
    w, h = tw + 2*padx, size + 2*pady
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    rrect(ctx, -w/2, -h/2, w, h, h/2); ctx.set_source_rgba(*bg, alpha); ctx.fill()
    text(ctx, s, 0, size*0.36, size, fg, True, 'c', alpha); ctx.restore()
    return w, h

def card(ctx, x, y, w, h, alpha=1.0, color=WHITE, r=34):
    rrect(ctx, x+4, y+10, w, h, r); ctx.set_source_rgba(*NAVY, 0.08*alpha); ctx.fill()
    rrect(ctx, x, y, w, h, r); ctx.set_source_rgba(*color, alpha); ctx.fill()

def pop(ctx, t, start, cx, cy, dur=0.45):
    p = prog(t, start, dur); s = ease_back(p) if p > 0 else 0
    ctx.translate(cx, cy); ctx.scale(max(s, .001), max(s, .001)); ctx.translate(-cx, -cy)
    return clamp(p*2.5)

def slide(t, start, dur=0.45):
    p = ease_out(prog(t, start, dur)); return p, (1-p)*60

def background(ctx):
    ctx.set_source_rgb(*BG); ctx.paint()
    ctx.set_source_rgba(*BLUE, 0.07); ctx.set_line_width(2)
    for x in range(0, W, 60): ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in range(0, H, 60): ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    font(ctx, 34)
    a = ctx.text_extents("INFO CPNS 2026").x_advance + 56
    b = ctx.text_extents("KEMDIKTISAINTEK").x_advance + 56
    x0 = (W - (a + b + 14)) / 2
    pill(ctx, "INFO CPNS 2026", x0 + a/2, 300, 34, BLUE, WHITE, padx=28, pady=16)
    pill(ctx, "KEMDIKTISAINTEK", x0 + a + 14 + b/2, 300, 34, AMBER, NAVY, padx=28, pady=16)
    text(ctx, "www.fungsional.id", W/2, 382, 28, GREY, False)
    # bottom brand strip
    text(ctx, "Sumber: kemdiktisaintek.go.id | bakom.ri", W/2, 1660, 24, GREY, False)

def fmt(n): return f"{n:,}".replace(",", ".")

def title(ctx, t, s, y=520, size=64, start=0.1):
    p, dy = slide(t, start)
    text(ctx, s, W/2, y + dy, size, NAVY, True, 'c', p)

EV = []

# ---------------- scenes ----------------
def s1(ctx, t, ev):
    background(ctx)
    ctx.save(); a = pop(ctx, t, 0.05, W/2, 560)
    pill(ctx, "SEGERA DIBUKA!", W/2, 560, 54, RED, WHITE, padx=40, pady=20, alpha=a, rot=-0.03); ctx.restore()
    p = ease_out(prog(t, 0.3, 1.4))
    n = int(10456 * p)
    ctx.save(); a = pop(ctx, t, 0.25, W/2, 800, 0.4)
    text(ctx, fmt(n), W/2, 860, 210, BLUE, True, 'c', a); ctx.restore()
    pa, dy = slide(t, 1.0)
    text(ctx, "FORMASI CPNS 2026", W/2, 990 + dy, 76, NAVY, True, 'c', pa)
    pb, dy = slide(t, 1.5)
    para(ctx, "Kementerian Pendidikan Tinggi, Sains, dan Teknologi siap rekrut dosen, tendik, guru & nakes",
         W/2, 1110 + dy, 44, 900, NAVY, False, alpha=pb)
    pc, dy = slide(t, 2.4)
    ctx.save(); a = pop(ctx, t, 2.4, W/2, 1390)
    pill(ctx, "Cek rinciannya »", W/2, 1390, 46, AMBER, NAVY, padx=40, pady=22, alpha=a); ctx.restore()
    if not ev: ev += [(0.05, 'pop'), (0.3, 'whoosh'), (1.7, 'ding'), (2.4, 'pop')]

def s2(ctx, t, ev):
    background(ctx)
    title(ctx, t, "RINCIAN FORMASI", 520)
    rows = [("10.022", "Dosen & Tendik", "PTN, LLDIKTI & unit kementerian", BLUE),
            ("225", "Guru", "SMA Unggul Garuda", GREEN),
            ("209", "Tenaga Kependidikan", "SMA Unggul Garuda", AMBER)]
    y = 600
    for i, (num, lab, sub, col) in enumerate(rows):
        st = 0.5 + i*0.7
        p, dy = slide(t, st)
        if p <= 0: y += 250; continue
        ctx.save(); ctx.translate(0, dy)
        card(ctx, 90, y, 900, 220, p)
        rrect(ctx, 90, y, 22, 220, 11); ctx.set_source_rgba(*col, p); ctx.fill()
        text(ctx, num, 150, y + 128, 92, col if col != AMBER else (0.85, 0.55, 0.0), True, 'l', p)
        font(ctx, 92); nx = 150 + ctx.text_extents("10.022").x_advance + 40
        para(ctx, lab, nx, y + 95, 40, 940 - nx, NAVY, True, 1.15, p, 'l')
        text(ctx, sub, nx, y + 170, 30, GREY, False, 'l', p)
        ctx.restore(); y += 250
    pb, dy = slide(t, 3.0)
    ctx.save(); a = pop(ctx, t, 3.0, W/2, 1440)
    pill(ctx, "Total 10.456 formasi", W/2, 1440, 50, NAVY, WHITE, padx=40, pady=22, alpha=a); ctx.restore()
    if not ev: ev += [(0.1, 'whoosh'), (0.5, 'pop'), (1.2, 'pop'), (1.9, 'pop'), (3.0, 'ding')]

def s3(ctx, t, ev):
    background(ctx)
    title(ctx, t, "TERSEBAR DI MANA?", 520)
    tiles = [("124", "Perguruan Tinggi Negeri"), ("26", "Unit Kerja Kementerian"),
             ("13", "LLDIKTI"), ("7", "SMA Unggul Garuda")]
    for i, (n, lab) in enumerate(tiles):
        cx = 90 + (i % 2) * 465; cy = 610 + (i // 2) * 390
        st = 0.5 + i*0.45
        ctx.save(); a = pop(ctx, t, st, cx + 217, cy + 175)
        card(ctx, cx, cy, 435, 350, a)
        text(ctx, n, cx + 217, cy + 175, 140, BLUE, True, 'c', a)
        para(ctx, lab, cx + 217, cy + 250, 36, 380, NAVY, True, 1.15, a)
        ctx.restore()
    pb, dy = slide(t, 2.6)
    para(ctx, "Peluang besar buat lulusan pendidikan, kesehatan & bidang ilmu lain",
         W/2, 1450 + dy, 40, 880, NAVY, False, alpha=pb)
    if not ev: ev += [(0.1, 'whoosh')] + [(0.5 + i*0.45, 'pop') for i in range(4)]

def s4(ctx, t, ev):
    background(ctx)
    title(ctx, t, "CATAT JADWALNYA", 520)
    items = [("3 DES 2026", "Rincian formasi tayang di SSCASN"),
             ("s.d. 21 DES 2026", "Target batas pendaftaran"),
             ("DES 2026", "Seleksi administrasi"),
             ("JAN-MAR 2027", "SKD & SKB (perkiraan)")]
    x = 170; y0 = 640; step = 205
    pl = ease_out(prog(t, 0.4, 2.4))
    ctx.set_source_rgba(*FILL, 1); ctx.set_line_width(10)
    ctx.move_to(x, y0); ctx.line_to(x, y0 + step*3); ctx.stroke()
    ctx.set_source_rgb(*BLUE); ctx.move_to(x, y0); ctx.line_to(x, y0 + step*3*pl); ctx.stroke()
    for i, (d, lab) in enumerate(items):
        st = 0.4 + i*0.6; y = y0 + i*step
        ctx.save(); a = pop(ctx, t, st, x, y)
        ctx.arc(x, y, 30, 0, 2*math.pi); ctx.set_source_rgba(*(AMBER if i == 1 else BLUE), a); ctx.fill()
        text(ctx, str(i+1), x, y + 13, 34, WHITE if i != 1 else NAVY, True, 'c', a); ctx.restore()
        p, dx = slide(t, st + 0.1)
        text(ctx, d, x + 70 + dx, y - 4, 50, RED if i == 1 else BLUE, True, 'l', p)
        text(ctx, lab, x + 70 + dx, y + 54, 36, NAVY, False, 'l', p)
    pb, dy = slide(t, 3.2)
    para(ctx, "Jadwal bisa berubah, selalu cek pengumuman resmi", W/2, 1470 + dy, 36, 900, GREY, False, alpha=pb)
    if not ev: ev += [(0.1, 'whoosh')] + [(0.4 + i*0.6, 'tick') for i in range(4)] + [(1.0, 'buzz')]

def s5(ctx, t, ev):
    background(ctx)
    title(ctx, t, "TAHAPAN SELEKSI", 520)
    steps = [("1", "Seleksi Administrasi"), ("2", "SKD (Seleksi Kompetensi Dasar)"),
             ("3", "SKB: microteaching, wawancara, psikotes*")]
    y = 610
    for i, (n, lab) in enumerate(steps):
        st = 0.4 + i*0.6; p, dy = slide(t, st)
        ctx.save(); ctx.translate(0, dy)
        card(ctx, 90, y, 900, 150, p)
        ctx.arc(170, y + 75, 44, 0, 2*math.pi); ctx.set_source_rgba(*BLUE, p); ctx.fill()
        text(ctx, n, 170, y + 93, 50, WHITE, True, 'c', p)
        para(ctx, lab, 240, y + 66 if len(wrap(ctx, lab, 40, 720)) > 1 else y + 90, 40, 720, NAVY, True, 1.15, p, 'l')
        ctx.restore(); y += 180
    pa, dy = slide(t, 2.2)
    text(ctx, "*disesuaikan dengan jabatan", W/2, 1160 + dy, 30, GREY, False, 'c', pa)
    ctx.save(); a = pop(ctx, t, 2.8, W/2, 1330)
    card(ctx, 90, 1240, 900, 180, a, (0xE8/255, 0xF7/255, 0xEF/255))
    text(ctx, "Kuota disabilitas", W/2, 1310, 40, GREEN, True, 'c', a)
    text(ctx, "minimal 2% dari total formasi", W/2, 1372, 38, NAVY, False, 'c', a)
    ctx.restore()
    if not ev: ev += [(0.1, 'whoosh'), (0.4, 'pop'), (1.0, 'pop'), (1.6, 'pop'), (2.8, 'ding')]

def s6(ctx, t, ev):
    background(ctx)
    title(ctx, t, "SIAPKAN DARI SEKARANG", 520, 60)
    tips = ["Buat akun SSCASN lebih awal",
            "Cek kualifikasi pendidikan tiap formasi",
            "Siapkan dokumen sesuai syarat",
            "Latihan soal SKD & SKB sejak dini"]
    for i, s in enumerate(tips):
        st = 0.4 + i*0.5; p, dx = slide(t, st)
        y = 640 + i*140
        ctx.save(); ctx.translate(dx, 0)
        card(ctx, 90, y, 900, 112, p, r=28)
        ctx.arc(150, y + 56, 26, 0, 2*math.pi); ctx.set_source_rgba(*GREEN, p); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, p); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(138, y + 57); ctx.line_to(147, y + 67); ctx.line_to(163, y + 46); ctx.stroke()
        text(ctx, s, 200, y + 70, 36, NAVY, True, 'l', p)
        ctx.restore()
    pb, dy = slide(t, 2.6)
    text(ctx, "Info resmi:", W/2, 1260 + dy, 36, GREY, False, 'c', pb)
    text(ctx, "sscasn.bkn.go.id", W/2, 1325 + dy, 44, BLUE, True, 'c', pb)
    text(ctx, "osdm.kemdiktisaintek.go.id/pengadaan", W/2, 1390 + dy, 38, BLUE, True, 'c', pb)
    if not ev: ev += [(0.1, 'whoosh')] + [(0.4 + i*0.5, 'pop') for i in range(4)] + [(2.6, 'ding')]

def s7(ctx, t, ev):
    background(ctx)
    pa, dy = slide(t, 0.1)
    para(ctx, "Lagi siapin diri untuk formasi", W/2, 560 + dy, 52, 900, NAVY, False, alpha=pa)
    ctx.save(); a = pop(ctx, t, 0.5, W/2, 700)
    pill(ctx, "KEMDIKTISAINTEK?", W/2, 700, 70, AMBER, NAVY, padx=44, pady=24, alpha=a, rot=-0.03); ctx.restore()
    pb, dy = slide(t, 1.2)
    para(ctx, "Belajar langsung bareng Tim ASN Kemdiktisaintek: materi, latihan soal & strategi lolos",
         W/2, 880 + dy, 46, 880, NAVY, True, alpha=pb)
    pc = ease_out(prog(t, 2.2, 0.5))
    ctx.save(); a = pop(ctx, t, 2.2, W/2, 1190)
    card(ctx, 110, 1100, 860, 180, a, BLUE)
    text(ctx, "Kunjungi", W/2, 1165, 36, WHITE, False, 'c', a)
    text(ctx, "www.fungsional.id", W/2, 1240, 68, WHITE, True, 'c', a)
    ctx.restore()
    # pulse arrow under
    if t > 2.8:
        k = 0.5 + 0.5*math.sin((t - 2.8)*6)
        text(ctx, "Klik link di bio / ketik di browser", W/2, 1380, 34, GREY, False, 'c', 0.6 + 0.4*k)
    if not ev: ev += [(0.1, 'whoosh'), (0.5, 'pop'), (1.2, 'pop'), (2.2, 'tada')]

SCENES = [(s1, 4.5), (s2, 7.0), (s3, 6.5), (s4, 7.5), (s5, 7.0), (s6, 7.0), (s7, 7.0)]

def frame(fn, t, dur, ev):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    fn(ctx, t, ev)
    # fade in/out
    f = min(clamp(t/0.25), clamp((dur - t)/0.25)) if fn is not s1 else clamp((dur - t)/0.25)
    if fn is s7: f = clamp(t/0.25)
    if f < 1:
        ctx.set_source_rgba(*BG, 1 - f); ctx.paint()
    return surf

def render(idx, out):
    fn, dur = SCENES[idx]; ev = []
    tmp = out[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18',
                          '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(int(dur*FPS)):
        p.stdin.write(frame(fn, i/FPS, dur, ev).get_data())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.rename(tmp, out)
    return ev

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'still':
        idx, t = int(sys.argv[2]), float(sys.argv[3])
        fn, dur = SCENES[idx]; frame(fn, t, dur, [1]).write_to_png(sys.argv[4])
    elif cmd == 'scene':
        idx = int(sys.argv[2]); ev = render(idx, f'sc{idx}.mp4')
        json.dump(ev, open(f'ev{idx}.json', 'w'))
