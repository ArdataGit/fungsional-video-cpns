import cairo, math, subprocess, sys, os, json
from base import (W, H, FPS, BLUE, AMBER, NAVY, WHITE, GREEN, RED, clamp, prog, ease_out, ease_back,
                    font, text, wrap, para, rrect, pill, card, pop, slide, fmt)

BGN = (0x0B/255, 0x16/255, 0x30/255)
INK = WHITE
SUB = (0.72, 0.78, 0.90)
LB = (0x7F/255, 0xB0/255, 1.0)
GOLD = (0.85, 0.55, 0.0)
TICK = ("INFO CPNS 2026  •  Kemdiktisaintek buka 10.456 formasi  •  Rincian tayang di SSCASN 3 Des 2026  •  "
        "Target pendaftaran s.d. 21 Des 2026  •  Persiapan bareng Tim ASN di www.fungsional.id  •  ")

def background(ctx, tg):
    ctx.set_source_rgb(*BGN); ctx.paint()
    # soft glow
    g = cairo.RadialGradient(W/2, 900, 50, W/2, 900, 1100)
    g.add_color_stop_rgba(0, *BLUE, 0.35); g.add_color_stop_rgba(1, *BLUE, 0)
    ctx.set_source(g); ctx.paint()
    # moving diagonal lines
    ctx.set_source_rgba(1, 1, 1, 0.04); ctx.set_line_width(3)
    off = (tg * 40) % 120
    for x in range(-H, W + H, 120):
        ctx.move_to(x + off, 0); ctx.line_to(x + off - H*0.6, H)
    ctx.stroke()
    # header: LIVE pill
    font(ctx, 34)
    a = ctx.text_extents("INFO CPNS").x_advance + 100
    b = ctx.text_extents("KEMDIKTISAINTEK").x_advance + 56
    x0 = (W - (a + b + 14)) / 2
    rrect(ctx, x0, 266, a, 68, 34); ctx.set_source_rgb(*RED); ctx.fill()
    k = 0.5 + 0.5*math.sin(tg*5)
    ctx.arc(x0 + 40, 300, 11, 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, 0.4 + 0.6*k); ctx.fill()
    text(ctx, "INFO CPNS", x0 + 62, 312, 34, WHITE, True, 'l')
    rrect(ctx, x0 + a + 14, 266, b, 68, 34); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    text(ctx, "KEMDIKTISAINTEK", x0 + a + 14 + b/2, 312, 34, AMBER, True, 'c')
    text(ctx, "www.fungsional.id", W/2, 390, 28, SUB, False)
    # ticker
    y = 1690
    ctx.rectangle(0, y, W, 74); ctx.set_source_rgb(*RED); ctx.fill()
    font(ctx, 32, True); tw = ctx.text_extents(TICK).x_advance
    x = 230 - (tg * 140) % tw
    ctx.save(); ctx.rectangle(220, y, W - 220, 74); ctx.clip()
    while x < W:
        text(ctx, TICK, x, y + 49, 32, WHITE, True, 'l'); x += tw
    ctx.restore()
    ctx.rectangle(0, y, 220, 74); ctx.set_source_rgb(*AMBER); ctx.fill()
    text(ctx, "TERKINI", 110, y + 49, 32, NAVY, True, 'c')
    text(ctx, "Sumber: kemdiktisaintek.go.id | bakom.ri", W/2, 1640, 24, SUB, False)

def title(ctx, t, s, y=520, size=64, start=0.1):
    p, dy = slide(t, start)
    text(ctx, s, W/2, y + dy, size, INK, True, 'c', p)
    font(ctx, size); w = ctx.text_extents(s).x_advance
    pl = ease_out(prog(t, start + 0.2, 0.5))
    rrect(ctx, W/2 - 60*pl, y + 26, 120*pl, 10, 5); ctx.set_source_rgba(*AMBER, p); ctx.fill()

def s1(ctx, t, ev):
    ctx.save(); a = pop(ctx, t, 0.05, W/2, 560)
    pill(ctx, "SEGERA DIBUKA!", W/2, 560, 54, RED, WHITE, padx=40, pady=20, alpha=a, rot=-0.03); ctx.restore()
    n = int(10456 * ease_out(prog(t, 0.3, 1.4)))
    ctx.save(); a = pop(ctx, t, 0.25, W/2, 800, 0.4)
    text(ctx, fmt(n), W/2, 860, 210, AMBER, True, 'c', a); ctx.restore()
    pa, dy = slide(t, 1.0)
    text(ctx, "FORMASI CPNS 2026", W/2, 990 + dy, 76, INK, True, 'c', pa)
    pb, dy = slide(t, 2.5)
    para(ctx, "Kementerian Pendidikan Tinggi, Sains, dan Teknologi siap rekrut dosen, tendik, guru & nakes",
         W/2, 1110 + dy, 44, 900, SUB, False, alpha=pb)
    ctx.save(); a = pop(ctx, t, 9.2, W/2, 1390)
    pill(ctx, "Cek rinciannya »", W/2, 1390, 46, AMBER, NAVY, padx=40, pady=22, alpha=a); ctx.restore()
    if not ev: ev += [(0.05, 'pop'), (0.3, 'whoosh'), (1.7, 'ding'), (9.2, 'pop')]

def s2(ctx, t, ev):
    title(ctx, t, "RINCIAN FORMASI", 520)
    rows = [("10.022", "Dosen & Tendik", "PTN, LLDIKTI & unit kementerian", BLUE),
            ("225", "Guru", "SMA Unggul Garuda", GREEN),
            ("209", "Tenaga Kependidikan", "SMA Unggul Garuda", AMBER)]
    y = 620
    for i, (num, lab, sub, col) in enumerate(rows):
        p, dy = slide(t, [1.6, 6.5, 9.4][i])
        if p > 0:
            ctx.save(); ctx.translate(0, dy)
            card(ctx, 90, y, 900, 220, p)
            rrect(ctx, 90, y, 22, 220, 11); ctx.set_source_rgba(*col, p); ctx.fill()
            text(ctx, num, 150, y + 128, 92, col if col != AMBER else GOLD, True, 'l', p)
            font(ctx, 92); nx = 150 + ctx.text_extents("10.022").x_advance + 40
            text(ctx, lab, nx, y + 100, 40, NAVY, True, 'l', p)
            text(ctx, sub, nx, y + 160, 30, (0.45, 0.5, 0.6), False, 'l', p)
            ctx.restore()
        y += 250
    ctx.save(); a = pop(ctx, t, 12.2, W/2, 1450)
    pill(ctx, "Total 10.456 formasi", W/2, 1450, 50, AMBER, NAVY, padx=40, pady=22, alpha=a); ctx.restore()
    if not ev: ev += [(0.1, 'whoosh'), (1.6, 'pop'), (6.5, 'pop'), (9.4, 'pop'), (12.2, 'ding')]

def s3(ctx, t, ev):
    title(ctx, t, "TERSEBAR DI MANA?", 520)
    tiles = [("124", "Perguruan Tinggi Negeri"), ("26", "Unit Kerja Kementerian"),
             ("13", "LLDIKTI"), ("7", "SMA Unggul Garuda")]
    for i, (n, lab) in enumerate(tiles):
        cx = 90 + (i % 2)*465; cy = 620 + (i // 2)*390; st = [1.6, 4.5, 6.9, 9.3][i]
        ctx.save(); a = pop(ctx, t, st, cx + 217, cy + 175)
        card(ctx, cx, cy, 435, 350, a)
        text(ctx, n, cx + 217, cy + 175, 140, BLUE, True, 'c', a)
        para(ctx, lab, cx + 217, cy + 250, 36, 380, NAVY, True, 1.15, a)
        ctx.restore()
    pb, dy = slide(t, 11.0)
    para(ctx, "Peluang besar buat lulusan pendidikan, kesehatan & bidang ilmu lain",
         W/2, 1460 + dy, 40, 880, SUB, False, alpha=pb)
    if not ev: ev += [(0.1, 'whoosh')] + [(s, 'pop') for s in [1.6, 4.5, 6.9, 9.3]]

def s4(ctx, t, ev):
    title(ctx, t, "CATAT JADWALNYA", 520)
    items = [("3 DES 2026", "Rincian formasi tayang di SSCASN"),
             ("s.d. 21 DES 2026", "Target batas pendaftaran"),
             ("DES 2026", "Seleksi administrasi"),
             ("JAN-MAR 2027", "SKD & SKB (perkiraan)")]
    starts = [1.9, 6.9, 10.3, 12.6]
    x = 170; y0 = 660; step = 205
    ctx.set_source_rgba(1, 1, 1, 0.15); ctx.set_line_width(10)
    ctx.move_to(x, y0); ctx.line_to(x, y0 + step*3); ctx.stroke()
    pl = ease_out(prog(t, starts[0], starts[3] - starts[0]))
    ctx.set_source_rgb(*AMBER); ctx.move_to(x, y0); ctx.line_to(x, y0 + step*3*pl); ctx.stroke()
    for i, (d, lab) in enumerate(items):
        st = starts[i]; y = y0 + i*step
        ctx.save(); a = pop(ctx, t, st, x, y)
        ctx.arc(x, y, 30, 0, 2*math.pi); ctx.set_source_rgba(*(RED if i == 1 else AMBER), a); ctx.fill()
        text(ctx, str(i+1), x, y + 13, 34, WHITE if i == 1 else NAVY, True, 'c', a); ctx.restore()
        p, dx = slide(t, st + 0.1)
        text(ctx, d, x + 70 + dx, y - 4, 50, (1, 0.45, 0.45) if i == 1 else LB, True, 'l', p)
        text(ctx, lab, x + 70 + dx, y + 54, 36, INK, False, 'l', p)
    pb, dy = slide(t, 15.0)
    para(ctx, "Jadwal bisa berubah, selalu cek pengumuman resmi", W/2, 1490 + dy, 34, 900, SUB, False, alpha=pb)
    if not ev: ev += [(0.1, 'whoosh')] + [(s, 'tick') for s in starts] + [(starts[1], 'buzz')]

def s5(ctx, t, ev):
    title(ctx, t, "TAHAPAN SELEKSI", 520)
    steps = [("1", "Seleksi Administrasi"), ("2", "SKD (Seleksi Kompetensi Dasar)"),
             ("3", "SKB: microteaching, wawancara, psikotes*")]
    starts = [1.5, 3.2, 4.8]
    y = 620
    for i, (n, lab) in enumerate(steps):
        p, dy = slide(t, starts[i])
        if p > 0:
            ctx.save(); ctx.translate(0, dy)
            card(ctx, 90, y, 900, 150, p)
            ctx.arc(170, y + 75, 44, 0, 2*math.pi); ctx.set_source_rgba(*BLUE, p); ctx.fill()
            text(ctx, n, 170, y + 93, 50, WHITE, True, 'c', p)
            two = len(wrap(ctx, lab, 40, 720)) > 1
            para(ctx, lab, 240, y + 66 if two else y + 90, 40, 720, NAVY, True, 1.15, p, 'l')
            ctx.restore()
        y += 180
    pa, dy = slide(t, 7.0)
    text(ctx, "*disesuaikan dengan jabatan", W/2, 1180 + dy, 30, SUB, False, 'c', pa)
    ctx.save(); a = pop(ctx, t, 11.4, W/2, 1350)
    card(ctx, 90, 1260, 900, 180, a, (0xE8/255, 0xF7/255, 0xEF/255))
    text(ctx, "Kuota disabilitas", W/2, 1330, 40, GREEN, True, 'c', a)
    text(ctx, "minimal 2% dari total formasi", W/2, 1392, 38, NAVY, False, 'c', a)
    ctx.restore()
    if not ev: ev += [(0.1, 'whoosh')] + [(s, 'pop') for s in starts] + [(11.4, 'ding')]

def s6(ctx, t, ev):
    title(ctx, t, "SIAPKAN DARI SEKARANG", 520, 60)
    tips = ["Buat akun SSCASN lebih awal", "Cek kualifikasi pendidikan tiap formasi",
            "Siapkan dokumen sesuai syarat", "Latihan soal SKD & SKB sejak dini"]
    starts = [0.6, 1.4, 2.2, 3.0]
    for i, s in enumerate(tips):
        p, dx = slide(t, starts[i]); y = 640 + i*140
        if p <= 0: continue
        ctx.save(); ctx.translate(dx, 0)
        card(ctx, 90, y, 900, 112, p, r=28)
        ctx.arc(150, y + 56, 26, 0, 2*math.pi); ctx.set_source_rgba(*GREEN, p); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, p); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(138, y + 57); ctx.line_to(147, y + 67); ctx.line_to(163, y + 46); ctx.stroke()
        text(ctx, s, 200, y + 70, 36, NAVY, True, 'l', p)
        ctx.restore()
    pb, dy = slide(t, 4.2)
    text(ctx, "Info resmi:", W/2, 1260 + dy, 36, SUB, False, 'c', pb)
    text(ctx, "sscasn.bkn.go.id", W/2, 1325 + dy, 44, LB, True, 'c', pb)
    text(ctx, "osdm.kemdiktisaintek.go.id/pengadaan", W/2, 1390 + dy, 38, LB, True, 'c', pb)
    if not ev: ev += [(0.1, 'whoosh')] + [(s, 'pop') for s in starts] + [(4.2, 'ding')]

def s7(ctx, t, ev):
    pa, dy = slide(t, 0.1)
    para(ctx, "Lagi siapin diri untuk formasi", W/2, 560 + dy, 52, 900, INK, False, alpha=pa)
    ctx.save(); a = pop(ctx, t, 1.8, W/2, 700)
    pill(ctx, "KEMDIKTISAINTEK?", W/2, 700, 70, AMBER, NAVY, padx=44, pady=24, alpha=a, rot=-0.03); ctx.restore()
    pb, dy = slide(t, 3.2)
    para(ctx, "Belajar langsung bareng Tim ASN Kemdiktisaintek: materi, latihan soal & strategi lolos",
         W/2, 880 + dy, 46, 880, INK, True, alpha=pb)
    ctx.save(); a = pop(ctx, t, 6.6, W/2, 1190)
    card(ctx, 110, 1100, 860, 180, a, RED)
    text(ctx, "Kunjungi", W/2, 1165, 36, WHITE, False, 'c', a)
    text(ctx, "www.fungsional.id", W/2, 1240, 68, WHITE, True, 'c', a)
    ctx.restore()
    if t > 7.2:
        k = 0.5 + 0.5*math.sin((t - 7.2)*6)
        text(ctx, "Klik link di bio / ketik di browser", W/2, 1380, 34, SUB, False, 'c', 0.6 + 0.4*k)
    if not ev: ev += [(0.1, 'whoosh'), (1.8, 'pop'), (3.2, 'pop'), (6.6, 'tada')]

FNS = [s1, s2, s3, s4, s5, s6, s7]
BASE = [4.5, 5.0, 5.5, 10.0, 9.0, 8.0, 9.0]
VO_START = 0.3

def durs():
    d = json.load(open('vo_durs.json')) if os.path.exists('vo_durs.json') else [0]*7
    return [max(BASE[i], VO_START + d[i] + 0.7) for i in range(7)]

def frame(i, t, dur, off, ev):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    background(ctx, off + t)
    FNS[i](ctx, t, ev)
    return surf

def render(i, out):
    D = durs(); dur = D[i]; off = sum(D[:i]); ev = []
    tmp = out[:-4] + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18',
                          '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(round(dur*FPS)):
        p.stdin.write(frame(i, f/FPS, dur, off, ev).get_data())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.rename(tmp, out)
    json.dump(ev, open(f'nev{i}.json', 'w'))

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        i, t = int(sys.argv[2]), float(sys.argv[3]); D = durs()
        frame(i, t, D[i], sum(D[:i]), [1]).write_to_png(sys.argv[4])
    else:
        render(int(sys.argv[2]), f'ns{sys.argv[2]}.mp4')
