"""Seri SOAL PER FORMASI CPNS 2026-2027 untuk fungsional.id.

Alur video: 1) sapaan "Sahabat Fungsional" + penjelasan singkat formasi  2) pembahasan soal teknis formasi
            3) penutup + CTA ratusan soal & pembahasan terbaru formasi tsb di fungsional.id
Platform:  'short' -> 9:16 1080x1920, 1 soal (±1,5-2 menit)
           'yt'    -> 16:9 1920x1080, beberapa soal, minimal 10,5 menit

Pakai:  cd /home/claude/work/formasi
        python3 formasi.py info   <nama>   # durasi, chapter, daftar narasi VO yang perlu dibuat
        python3 formasi.py stills <nama>   # PNG cek tata letak
        python3 formasi.py all    <nama>   # render + musik/SFX + VO -> <nama>/<nama>.mp4
Isi di cfgs_formasi.py -> F['<nama>'].  VO (hemat): aud/<nama>_buka.mp3, _q1.._qN.mp3 (baca soal saja), _tutup.mp3.
VO yang belum ada diganti jeda senyap (untuk uji tampilan).
"""
import sys, os, math, subprocess
import cairo
sys.path.insert(0, '/home/claude/work'); sys.path.insert(0, '/home/claude/work/tmpl'); sys.path.insert(0, '/home/claude/work/yt')
sys.path.insert(0, '/home/claude/work/formasi')
from render import (BLUE, AMBER, NAVY, BG, WHITE, RED, GREEN, GREY, clamp, prog, ease_out, font, text, wrap, para,
                    rrect, pill, pop, check)
import tmpl
from tmpl import opt_card, DY
import yt
from yt import _fix, count_for, LET, PINK

FPS = 30
AUD = '/home/claude/work/formasi/aud'
VO_LEAD = 0.5          # VO mulai 0,5 dtk setelah adegan dimulai


def vo_dur(path, fallback_text):
    if os.path.exists(path):
        return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).decode())
    return len(fallback_text) / 14.0     # perkiraan ±14 karakter/detik


def seq(n, t0, t1):
    """waktu muncul n elemen tersebar merata di [t0, t1]"""
    if n <= 1: return [t0]
    return [t0 + i*(t1 - t0)/(n - 1) for i in range(n)]


# =====================================================================  SHORT 9:16
class PC:  # konfigurasi bingkai untuk tmpl.background
    def __init__(self, header): self.header = header


def short_scenes(cfg, name):
    from render import W, H
    S = cfg['soals'][0]
    C = PC(f"SOAL CPNS {cfg['singkat'].upper()}")
    info = cfg['info']
    d_buka = vo_dur(f'{AUD}/{name}_buka.mp3', cfg['n_buka'])
    d_q = vo_dur(f'{AUD}/{name}_q1.mp3', S.get('n_soal', S['q']))
    d_tutup = vo_dur(f'{AUD}/{name}_tutup.mp3', cfg['n_tutup'])

    # ---------- 1. SAPAAN + FORMASI ----------
    rows = [("Pendidikan", info['pendidikan']), ("Penempatan", info['instansi'])]
    tugas = info['tugas'][:3]
    T = seq(len(rows) + len(tugas), 2.2, max(3.0, VO_LEAD + d_buka - 2.0))
    def s_buka(ctx, t):
        tmpl.background(ctx, C)
        ctx.save(); a = pop(ctx, t, 0.0, W/2, 330, 0.3); pill(ctx, "Halo, Sahabat Fungsional!", W/2, 330, 46, NAVY, WHITE, alpha=a); ctx.restore()
        ctx.save(); a = pop(ctx, t, 0.15, W/2, 430, 0.3); text(ctx, "FORMASI CPNS 2026-2027", W/2, 445, 40, BLUE, True, 'c', a); ctx.restore()
        nm = cfg['formasi']; font(ctx, 84); sz = 84
        lines = wrap(ctx, nm, sz, W - 120, True)
        while len(lines) > 2 and sz > 50: sz -= 4; lines = wrap(ctx, nm, sz, W - 120, True)
        ctx.save(); a = pop(ctx, t, 0.3, W/2, 560, 0.3)
        for j, ln in enumerate(lines): text(ctx, ln, W/2, 570 + j*sz*1.1, sz, NAVY, True, 'c', a)
        ctx.restore()
        y = 570 + len(lines)*sz*1.1 + 20
        for k, (lab, val) in enumerate(rows):
            a = ease_out(prog(t, T[k], 0.35))
            rrect(ctx, 60, y, W - 120, 108, 24); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
            ctx.set_source_rgba(*BLUE, 0.3*a); ctx.set_line_width(3); ctx.stroke()
            text(ctx, lab.upper(), 95, y + 42, 26, BLUE, True, 'l', a)
            font(ctx, 32, False); vs = 32
            while ctx.text_extents(val).x_advance > W - 200 and vs > 22: vs -= 2; font(ctx, vs, False)
            text(ctx, val, 95, y + 86, vs, NAVY, False, 'l', a)
            y += 128
        a = ease_out(prog(t, T[len(rows)], 0.35))
        pill(ctx, "TUGAS UTAMA", W/2, y + 30, 34, AMBER, NAVY, padx=28, pady=14, alpha=a)
        y += 85
        for k, s in enumerate(tugas):
            st = T[len(rows) + k]
            ctx.save(); a = pop(ctx, t, st, 120, y + 20, 0.3); check(ctx, 110, y + 22, 22, GREEN); ctx.restore()
            ls = wrap(ctx, s, 32, W - 240, True)
            for j, ln in enumerate(ls[:2]): text(ctx, ln, 150, y + 34 + j*40, 32, NAVY, True, 'l', ease_out(prog(t, st, 0.3)))
            y += 50 + 40*min(2, len(ls))
    s_buka.dur = max(8.0, VO_LEAD + d_buka + 0.8)
    s_buka.ev = [(0.0, 'whoosh'), (0.0, 'pop'), (0.15, 'pop'), (0.3, 'tada')] + [(x, 'pop') for x in T]
    s_buka.vo = f'{AUD}/{name}_buka.mp3'

    # ---------- 2a. SOAL (VO baca soal, lalu hitung mundur) ----------
    COUNT = count_for(S); CD = VO_LEAD + d_q + 0.6
    opts = list(zip(LET, S['opts']))
    def s_soal(ctx, t):
        tmpl.background(ctx, C)
        p = ease_out(prog(t, 0, 0.4))
        rrect(ctx, 50, 280, W - 100, 440, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill_preserve()
        ctx.set_source_rgba(*BLUE, 0.25*p); ctx.set_line_width(3); ctx.stroke()
        qs = 33 if len(S['q']) < 300 else 29
        para(ctx, S['q'], 85, 340, qs, 800, NAVY, False, 1.36, p, 'l')
        for i, (k, s) in enumerate(opts):
            y = 740 + i*126
            ctx.save(); a = pop(ctx, t, 0.6 + i*0.3, W/2, y + 56); opt_card(ctx, k, s, y, a); ctx.restore()
        if t > CD:
            rem = clamp(1 - (t - CD)/COUNT); cx, cy, r = 960, 330, 56
            ctx.new_path(); ctx.arc(cx, cy, r + 6, 0, 2*math.pi); ctx.set_source_rgb(*BG); ctx.fill()
            ctx.new_path(); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            ctx.new_path(); ctx.set_line_width(12); ctx.set_source_rgb(*RED)
            ctx.arc(cx, cy, r, -math.pi/2, -math.pi/2 + 2*math.pi*rem); ctx.stroke()
            text(ctx, str(max(0, math.ceil(COUNT - (t - CD)))), cx, cy + 21, 56, NAVY)
            text(ctx, "Butuh waktu lebih? Pause dulu!", W/2, 1405, 32, GREY, True, 'c', ease_out(prog(t, CD + 2, 0.5)))
    s_soal.dur = CD + COUNT + 0.4
    s_soal.ev = [(0.6 + i*0.3, 'pop') for i in range(5)] + [(CD + i, 'tick') for i in range(COUNT)]
    s_soal.vo = f'{AUD}/{name}_q1.mp3'

    # ---------- 2b. PEMBAHASAN (tanpa VO: teks + SFX) ----------
    G = 4.2; st0 = 1.2; n = len(S['steps']); t_ans = st0 + n*G
    ST = [st0 + k*G for k in range(n)]
    d_bahas = vo_dur(f'{AUD}/{name}_bahas.mp3', '') if os.path.exists(f'{AUD}/{name}_bahas.mp3') else 0
    if S.get('t_steps'):   # opsional: VO pembahasan (aud/<nama>_bahas.mp3), waktu tiap langkah & jawaban dari awal VO
        ST = [VO_LEAD + x for x in S['t_steps']]; t_ans = VO_LEAD + S['t_ans']
    tkp = 'scores' in S
    def s_bahas(ctx, t):
        tmpl.background(ctx, C)
        ctx.save(); a = pop(ctx, t, 0.0, W/2, 320); pill(ctx, "PEMBAHASAN", W/2, 320, 44, NAVY, WHITE, alpha=a); ctx.restore()
        for k, (s, kind) in enumerate(S['steps']):
            st = ST[k]
            if t < st: continue
            y = 400 + k*140
            col = {'n': BLUE, 'k': AMBER, 'r': RED}[kind]; fill = {'n': WHITE, 'k': (1, 0.97, 0.86), 'r': (1, 0.94, 0.94)}[kind]
            ctx.save(); a = pop(ctx, t, st, W/2, y + 60, 0.35)
            rrect(ctx, 50, y, W - 100, 120, 24); ctx.set_source_rgba(*fill, a); ctx.fill_preserve()
            ctx.set_source_rgba(*col, 0.8*a); ctx.set_line_width(4); ctx.stroke()
            ctx.new_path(); ctx.arc(115, y + 60, 34, 0, 2*math.pi); ctx.set_source_rgba(*col, a); ctx.fill()
            text(ctx, str(k + 1), 115, y + 72, 32, NAVY if kind == 'k' else WHITE, True, 'c', a)
            sz = 32; ls = wrap(ctx, s, sz, W - 260, True)
            if len(ls) > 2: sz = 27; ls = wrap(ctx, s, sz, W - 260, True)
            yy = y + 60 + sz*0.36 - (len(ls) - 1)*sz*0.6
            for j, ln in enumerate(ls[:3]): text(ctx, ln, 175, yy + j*sz*1.2, sz, NAVY, True, 'l', a)
            ctx.restore()
        yb = 400 + n*140 + 10
        if t > t_ans - 1.5:
            ctx.save(); a = pop(ctx, t, t_ans - 1.5, W/2, yb + 35)
            font(ctx, 32); ts = 32
            while ctx.text_extents("TRIK: " + S['trik']).x_advance > W - 160 and ts > 22: ts -= 2; font(ctx, ts)
            pill(ctx, "TRIK: " + S['trik'], W/2, yb + 35, ts, AMBER, NAVY, padx=26, pady=16, alpha=a); ctx.restore()
        if t > t_ans:
            ctx.save(); a = pop(ctx, t, t_ans, W/2, yb + 175, 0.5)
            rrect(ctx, 100, yb + 100, W - 200, 150, 36); ctx.set_source_rgba(*GREEN, a); ctx.fill()
            text(ctx, f"JAWABAN: {LET[S['ans']]}" + (" (skor 5)" if tkp else ""), W/2, yb + 160, 50, WHITE, True, 'c', a)
            rs = 40; font(ctx, rs)
            while ctx.text_extents(S['res']).x_advance > W - 260 and rs > 24: rs -= 2; font(ctx, rs)
            text(ctx, S['res'], W/2, yb + 220, rs, WHITE, True, 'c', a); ctx.restore()
    s_bahas.dur = max(t_ans + 4.5, VO_LEAD + d_bahas + 0.8)
    s_bahas.ev = [(0.0, 'whoosh')] + [(ST[k], {'r': 'buzz', 'k': 'ding'}.get(S['steps'][k][1], 'pop')) for k in range(n)] + [(t_ans - 1.5, 'ding'), (t_ans, 'tada')]
    if d_bahas: s_bahas.vo = f'{AUD}/{name}_bahas.mp3'

    # ---------- 3. PENUTUP + CTA ----------
    def s_tutup(ctx, t):
        ctx.set_source_rgb(*BLUE); ctx.paint(); tmpl.grid(ctx, (1, 1, 1), 0.06)
        p = ease_out(prog(t, 0.0, 0.5))
        para(ctx, f"Mau latihan Soal CPNS formasi {cfg['singkat']}?", W/2, 400 + 40*(1-p), 54, 940, WHITE, True, 1.2, p)
        items = [f"Ratusan soal teknis {cfg['singkat']}", "Pembahasan lengkap & terbaru", "Tryout CAT seperti ujian asli",
                 "Update formasi CPNS 2026-2027"]
        for i, s in enumerate(items):
            y = 680 + i*82
            ctx.save(); pop(ctx, t, 0.8 + i*0.4, 150, y); check(ctx, 150, y, 26, GREEN); ctx.restore()
            font(ctx, 36); fs = 36
            while ctx.text_extents(s).x_advance > W - 280 and fs > 26: fs -= 2; font(ctx, fs)
            text(ctx, s, 200, y + 13, fs, WHITE, True, 'l', ease_out(prog(t, 0.8 + i*0.4, 0.3)))
        ctx.save(); a = pop(ctx, t, 2.8, W/2, 1110, 0.5)
        pill(ctx, "Dapatkan di fungsional.id", W/2, 1110, 52, AMBER, NAVY, padx=46, pady=32, alpha=a, scale=1 + 0.04*math.sin(max(0, t - 3.3)*6))
        ctx.restore()
        para(ctx, "Follow buat soal formasi lainnya!", W/2, 1290, 40, 900, WHITE, False, alpha=ease_out(prog(t, 3.6, 0.4)))
    s_tutup.dur = max(7.0, VO_LEAD + d_tutup + 1.2)
    s_tutup.ev = [(0.0, 'whoosh')] + [(0.8 + i*0.4, 'tick') for i in range(4)] + [(2.8, 'tada'), (3.6, 'pop')]
    s_tutup.vo = f'{AUD}/{name}_tutup.mp3'

    sc = [s_buka, s_soal, s_bahas, s_tutup]
    out = []
    for i, f in enumerate(sc):
        g = tmpl.centered(f); g.__name__ = f"s{i}"; g.vo = getattr(f, 'vo', None); out.append(g)
    return out, (1080, 1920)


# =====================================================================  YOUTUBE 16:9
class FVid(yt.Video):
    def __init__(self, cfg, name):
        self.name = name
        cfg = dict(cfg, label=f"SOAL CPNS {cfg['singkat'].upper()}", badge="2026-2027",
                   sub="", judul="")
        self.d_buka = vo_dur(f'{AUD}/{name}_buka.mp3', cfg['n_buka'])
        self.d_tutup = vo_dur(f'{AUD}/{name}_tutup.mp3', cfg['n_tutup'])
        self.d_q = [vo_dur(f'{AUD}/{name}_q{i+1}.mp3', s.get('n_soal', s['q'])) for i, s in enumerate(cfg['soals'])]
        super().__init__(cfg)

    def make_intro(self):
        C = self.C; info = C['info']; W, H = yt.W, yt.H
        rows = [("Pendidikan", info['pendidikan']), ("Penempatan", info['instansi'])]
        tugas = info['tugas'][:4]
        T = seq(len(rows) + len(tugas) + 1, 2.2, max(3.5, VO_LEAD + self.d_buka - 2.5))
        def f(ctx, t):
            self.frame(ctx)
            ctx.save(); a = pop(ctx, t, 0.0, 480, 220, 0.3); pill(ctx, "Halo, Sahabat Fungsional!", 480, 220, 44, NAVY, WHITE, alpha=a); ctx.restore()
            ctx.save(); a = pop(ctx, t, 0.15, 480, 320, 0.3); text(ctx, "FORMASI CPNS 2026-2027", 480, 335, 40, BLUE, True, 'c', a); ctx.restore()
            nm = C['formasi']; sz = 78; lines = wrap(ctx, nm, sz, 820, True)
            while len(lines) > 3 and sz > 48: sz -= 4; lines = wrap(ctx, nm, sz, 820, True)
            ctx.save(); a = pop(ctx, t, 0.3, 480, 470, 0.3)
            for j, ln in enumerate(lines): text(ctx, ln, 480, 450 + j*sz*1.1, sz, NAVY, True, 'c', a)
            ctx.restore()
            ya = 450 + len(lines)*sz*1.1 + 40
            ctx.save(); a = pop(ctx, t, 0.6, 480, ya)
            pill(ctx, f"{self.N} SOAL + PEMBAHASAN", 480, ya, 48, AMBER, NAVY, padx=34, pady=20, alpha=a, rot=-0.02); ctx.restore()
            a = ease_out(prog(t, T[-1], 0.5))
            text(ctx, "Siapkan kertas & pena • Pause bila perlu", 480, 960, 30, GREY, True, 'c', a)
            # kartu info kanan
            p = ease_out(prog(t, 1.5, 0.5))
            rrect(ctx, 990, 140, 870, 840, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill_preserve()
            ctx.set_source_rgba(*BLUE, 0.25*p); ctx.set_line_width(3); ctx.stroke()
            y = 190
            for k, (lab, val) in enumerate(rows):
                a = ease_out(prog(t, T[k], 0.35))
                text(ctx, lab.upper(), 1040, y + 20, 26, BLUE, True, 'l', a)
                ls = wrap(ctx, val, 32, 770, False)
                for j, ln in enumerate(ls[:2]): text(ctx, ln, 1040, y + 66 + j*40, 32, NAVY, False, 'l', a)
                y += 100 + 40*min(2, len(ls))
            a = ease_out(prog(t, T[len(rows)], 0.35))
            pill(ctx, "TUGAS UTAMA", 1040 + 110, y + 10, 30, AMBER, NAVY, padx=24, pady=12, alpha=a)
            y += 70
            for k, s in enumerate(tugas):
                st = T[len(rows) + k]
                ctx.save(); pop(ctx, t, st, 1055, y + 10, 0.3); check(ctx, 1055, y + 10, 20, GREEN); ctx.restore()
                ls = wrap(ctx, s, 30, 730, True)
                for j, ln in enumerate(ls[:2]): text(ctx, ln, 1090, y + 21 + j*38, 30, NAVY, True, 'l', ease_out(prog(t, st, 0.3)))
                y += 30 + 38*min(2, len(ls))
        f.dur = max(10.0, VO_LEAD + self.d_buka + 1.0)
        f.ev = [(0.0, 'whoosh'), (0.0, 'pop'), (0.15, 'pop'), (0.3, 'tada'), (0.6, 'pop')] + [(x, 'pop') for x in T]
        f.vo = f'{AUD}/{self.name}_buka.mp3'
        return f

    def make_soal(self, i):
        S = self.S[i]; dq = self.d_q[i]; CD = VO_LEAD + dq + 0.6; COUNT = count_for(S); W = yt.W
        def f(ctx, t):
            self.frame(ctx, i)
            p = ease_out(prog(t, 0, 0.5))
            rrect(ctx, 60, 130, 860, 640, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill_preserve()
            ctx.set_source_rgba(*BLUE, 0.25*p); ctx.set_line_width(3); ctx.stroke()
            sz = 46 if len(S['q']) < 230 else (40 if len(S['q']) < 320 else 34)
            para(ctx, S['q'], 110, 220, sz, 760, NAVY, False, 1.45, p, 'l')
            for k, s in enumerate(S['opts']):
                y = 150 + k*125
                ctx.save(); a = pop(ctx, t, 0.6 + k*0.3, 1400, y + 50); yt.opt_row(ctx, 980, y, 880, 105, LET[k], s, a); ctx.restore()
            if t > CD:
                rem = clamp(1 - (t - CD)/COUNT); n = max(0, math.ceil(COUNT - (t - CD)))
                yt.ring(ctx, 490, 900, 72, rem, n)
                text(ctx, "Coba jawab!", 620, 890, 40, NAVY, True, 'l')
                text(ctx, "Pause kalau butuh waktu lebih", 620, 935, 28, GREY, True, 'l')
        f.dur = CD + COUNT + 0.6
        f.ev = [(0.0, 'whoosh')] + [(0.6 + k*0.3, 'pop') for k in range(5)] + [(CD + k, 'tick') for k in range(COUNT)]
        f.vo = f'{AUD}/{self.name}_q{i+1}.mp3'
        return f

    def make_outro(self):
        C = self.C; W = yt.W; keys = [LET[s['ans']] for s in self.S]
        rows = math.ceil(self.N / 10); per = math.ceil(self.N / rows)
        def f(ctx, t):
            ctx.set_source_rgb(*BLUE); ctx.paint(); yt.grid(ctx, (1, 1, 1), 0.06)
            p = ease_out(prog(t, 0, 0.5))
            text(ctx, f"Berapa skor kamu dari {self.N} soal?", W/2, 150 + 30*(1 - p), 56, WHITE, True, 'c', p)
            bs = 96 if rows == 1 else 80
            for k, l in enumerate(keys):
                r, c = k // per, k % per; nr = min(per, self.N - r*per)
                x = W/2 + (c - (nr - 1)/2)*140; y = 220 + r*(bs + 16)
                ctx.save(); a = pop(ctx, t, 0.8 + k*0.1, x, y + bs/2)
                rrect(ctx, x - bs/2, y, bs, bs, 18); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
                text(ctx, str(k + 1), x, y + bs*0.3, 22, GREY, True, 'c', a); text(ctx, l, x, y + bs*0.84, 44 if rows == 1 else 38, NAVY, True, 'c', a); ctx.restore()
            yb = 220 + rows*(bs + 16) + 70
            a = ease_out(prog(t, 2.4, 0.4))
            text(ctx, f"Mau latihan Soal CPNS formasi {C['singkat']} lebih banyak?", W/2, yb, 46, WHITE, True, 'c', a)
            items = [f"Ratusan soal teknis {C['singkat']}" if len(C['singkat']) <= 20 else "Ratusan soal teknis formasi ini",
                     "Pembahasan lengkap & terbaru", "Tryout CAT seperti ujian asli", "Update formasi CPNS 2026-2027"]
            for k, s in enumerate(items):
                x = 250 + (k % 2)*790; y = yb + 90 + (k // 2)*70
                ctx.save(); pop(ctx, t, 3.0 + k*0.3, x, y); check(ctx, x, y, 22, GREEN); ctx.restore()
                fs = 34; font(ctx, fs)
                while ctx.text_extents(s).x_advance > 700 and fs > 24: fs -= 2; font(ctx, fs)
                text(ctx, s, x + 40, y + 12, fs, WHITE, True, 'l', ease_out(prog(t, 3.0 + k*0.3, 0.3)))
            ctx.save(); a = pop(ctx, t, 4.6, W/2, 920, 0.5)
            pill(ctx, "Dapatkan di fungsional.id", W/2, 920, 54, AMBER, NAVY, padx=50, pady=28, alpha=a,
                 scale=1 + 0.03*math.sin(max(0, t - 5.1)*5)); ctx.restore()
            a = ease_out(prog(t, 5.6, 0.4))
            text(ctx, "Like, subscribe & nyalakan lonceng untuk soal formasi lainnya!", W/2, 1025, 32, WHITE, False, 'c', a)
        f.dur = max(14.0, VO_LEAD + self.d_tutup + 1.5)
        f.ev = [(0.0, 'whoosh')] + [(0.8 + k*0.1, 'tick') for k in range(self.N)] + [(3.0 + k*0.3, 'pop') for k in range(4)] + [(4.6, 'tada'), (5.6, 'ding')]
        f.vo = f'{AUD}/{self.name}_tutup.mp3'
        return f


# =====================================================================  RENDER
def render_one(args):
    k, path = args
    fn = SC[k]; Wd, Hd = SIZE
    n = int(round(fn.dur * FPS)); tmp = path[:-4] + ".tmp.mp4"
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{Wd}x{Hd}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wd, Hd)
    for fr in range(n):
        ctx = cairo.Context(surf); fn(ctx, fr / FPS); surf.flush(); pr.stdin.write(bytes(surf.get_data()))
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, path)


def still(fn, t, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, *SIZE); fn(cairo.Context(surf), t); surf.write_to_png(path)


def narasi(cfg, name):
    """Daftar narasi VO hemat: sapaan, tiap soal (teks soal saja, tanpa opsi), penutup."""
    out = [(f'{name}_buka', cfg['n_buka'])]
    for i, s in enumerate(cfg['soals']): out.append((f'{name}_q{i+1}', s.get('n_soal', s['q'])))
    out.append((f'{name}_tutup', cfg['n_tutup']))
    return out


SC, SIZE, VID = [], (0, 0), None
if __name__ == '__main__':
    from cfgs_formasi import F
    mode, name = sys.argv[1], sys.argv[2]
    cfg = F[name]
    if cfg['platform'] == 'short':
        assert len(cfg['soals']) == 1, "short = 1 soal"
        cfg['soals'][0] = {k: (_fix(v) if isinstance(v, str) else v) for k, v in cfg['soals'][0].items()}
        cfg['soals'][0]['opts'] = [_fix(o) for o in cfg['soals'][0]['opts']]
        cfg['soals'][0]['steps'] = [(_fix(a), b) for a, b in cfg['soals'][0]['steps']]
        SC, SIZE = short_scenes(cfg, name)
    else:
        VID = FVid(cfg, name); SC, SIZE = VID.scenes, (yt.W, yt.H)
    base = f'/home/claude/work/formasi/{name}'; os.makedirs(base, exist_ok=True); os.makedirs(AUD, exist_ok=True); os.chdir(base)
    tot = sum(s.dur for s in SC)
    if mode == 'info':
        print(f"{cfg['platform']} | {len(cfg['soals'])} soal | TOTAL {int(tot//60)}m{int(tot%60):02d}s")
        if VID:
            print("\n".join(VID.chapters()).replace("0:00 Intro", "0:00 Pengenalan Formasi"))
            if tot < yt.MIN_TOTAL: print("KURANG DARI 10,5 MENIT: tambah soal")
        print("\nNarasi VO (simpan mp3 ke", AUD + "):")
        n_ch = 0
        for k, s in narasi(cfg, name):
            n_ch += len(s); print(f"  {k}.mp3 {'(ada)' if os.path.exists(f'{AUD}/{k}.mp3') else '(BELUM)'}: {s}")
        print("Total karakter VO:", n_ch)
    elif mode == 'stills':
        os.makedirs('stills', exist_ok=True)
        for k in sorted({0, 1, 2, len(SC) - 1}):
            still(SC[k], SC[k].dur - 0.3, f'stills/{k:02d}.png')
        print("stills ->", base + '/stills')
    elif mode == 'all':
        if VID and tot < yt.MIN_TOTAL: sys.exit("Durasi < 10,5 menit: tambah soal")
        from multiprocessing import Pool
        os.makedirs('scenes', exist_ok=True)
        jobs = [(k, f'scenes/{k:02d}.mp4') for k in range(len(SC)) if not os.path.exists(f'scenes/{k:02d}.mp4')]
        with Pool(max(1, min(4, os.cpu_count() or 2))) as p: p.map(render_one, jobs)
        with open('scenes/list.txt', 'w') as f:
            for k in range(len(SC)): f.write(f"file '{k:02d}.mp4'\n")
        t0 = 0; ev = []; vos = []
        for s in SC:
            ev += [(round(t0 + a, 3), e) for a, e in s.ev]
            if getattr(s, 'vo', None) and os.path.exists(s.vo): vos.append((t0 + VO_LEAD, s.vo))
            t0 += s.dur
        open('events.txt', 'w').write(repr((ev, t0)))
        subprocess.run(['python3', '/home/claude/work/audio.py'], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'scenes/list.txt', '-c', 'copy', 'video.mp4'], check=True)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', 'video.mp4', '-i', 'music.wav']
        fc = "[1:a]volume=0.55[m];"
        for i, (o, p) in enumerate(vos):
            cmd += ['-i', p]; ms = int(o*1000); fc += f"[{i+2}:a]adelay={ms}|{ms},volume=1.6[v{i}];"
        fc += "[m]" + "".join(f"[v{i}]" for i in range(len(vos))) + f"amix=inputs={len(vos)+1}:normalize=0:duration=first,alimiter=limit=0.95[a]"
        cmd += ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', f'{name}.mp4']
        subprocess.run(cmd, check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2.5', '-i', f'{name}.mp4', '-frames:v', '1', '-q:v', '2', 'thumb.jpg'], check=True)
        if VID: open('chapters.txt', 'w').write("\n".join(VID.chapters()).replace("0:00 Intro", "0:00 Pengenalan Formasi") + "\n")
        print("selesai:", f'{base}/{name}.mp4', f"({int(tot//60)}m{int(tot%60):02d}s, VO {len(vos)} file)")
