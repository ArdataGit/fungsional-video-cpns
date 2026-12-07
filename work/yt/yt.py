"""Video YouTube panjang 16:9 (1920x1080) untuk fungsional.id: beberapa soal + pembahasan, total minimal 10 menit.

Pakai:  cd /home/claude/work/yt
        python3 yt.py info   <nama>   # cek durasi + chapter (wajib >= 10 menit)
        python3 yt.py stills <nama>   # PNG cek tata letak di <nama>/stills
        python3 yt.py all    <nama>   # render + musik/SFX + gabung -> <nama>/<nama>.mp4
Isi soal di cfgs_yt.py -> Y['<nama>'].
"""
import sys, os, math, subprocess
import cairo
sys.path.insert(0, '/home/claude/work'); sys.path.insert(0, '/home/claude/work/yt')
from render import (BLUE, AMBER, NAVY, BG, WHITE, RED, GREEN, GREY,
                    clamp, prog, ease_out, font, text, wrap, para, rrect, pill, pop, check)

W, H, FPS = 1920, 1080, 30
PINK = (0xE0/255, 0x5A/255, 0x9C/255)
BRAND = "fungsional.id"
LET = "ABCDE"
MIN_TOTAL = 630.0           # minimal 10,5 menit (aman di atas 10 menit)
STEP_BASE, STEP_MAX = 6.5, 8.0


def _fix(x):
    """Poppins tidak punya panah/centang unicode -> ganti ke karakter aman."""
    return (x.replace(" → ", " » ").replace("→", "»").replace(" ✓", " (benar)").replace(" ✗", " (salah)")
             .replace("≠", "bukan").replace("≥", ">=").replace("≤", "<=").replace("×", "x"))


def count_for(S):
    """Hitung mundur disesuaikan waktu baca (soal + opsi), maks 15 detik."""
    n = len(S['q']) + sum(len(o) for o in S['opts'])
    return int(min(15, max(10, round(n / 14))))


# ---------------- elemen dasar ----------------
def grid(ctx, col, alpha):
    ctx.set_source_rgba(*col, alpha); ctx.set_line_width(2)
    for x in range(0, W, 60): ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in range(0, H, 60): ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()


def opt_row(ctx, x, y, w, h, letter, s, a=1.0):
    rrect(ctx, x, y, w, h, 20)
    ctx.set_source_rgba(*WHITE, a); ctx.fill_preserve()
    ctx.set_source_rgba(*BLUE, 0.25*a); ctx.set_line_width(3); ctx.stroke()
    ctx.new_path(); ctx.arc(x + 50, y + h/2, 30, 0, 2*math.pi); ctx.set_source_rgba(*AMBER, a); ctx.fill()
    text(ctx, letter, x + 50, y + h/2 + 12, 32, NAVY, True, 'c', a)
    sz = 32
    lines = wrap(ctx, s, sz, w - 120, True)
    if len(lines) > 2: sz = 26; lines = wrap(ctx, s, sz, w - 120, True)
    lh = sz * 1.2
    yy = y + h/2 + sz*0.36 - (len(lines) - 1)*lh/2
    for i, ln in enumerate(lines):
        text(ctx, ln, x + 100, yy + i*lh, sz, NAVY, True, 'l', a)


def ring(ctx, cx, cy, r, rem, n):
    ctx.new_path(); ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.new_path(); ctx.set_line_width(14); ctx.set_source_rgb(*RED)
    ctx.arc(cx, cy, r, -math.pi/2, -math.pi/2 + 2*math.pi*rem); ctx.stroke()
    text(ctx, str(n), cx, cy + 24, 64, NAVY)


class Video:
    def __init__(self, cfg):
        self.C = cfg
        self.S = cfg['soals']
        for S in self.S:
            S['q'] = _fix(S['q']); S['trik'] = _fix(S['trik']); S['res'] = _fix(S['res'])
            S['opts'] = [_fix(o) for o in S['opts']]
            S['steps'] = [(_fix(a), b) for a, b in S['steps']]
            assert len(S['opts']) == 5, S['cat']
            if 'scores' in S:
                assert max(S['scores']) == 5 and S['scores'][S['ans']] == 5, "TKP: jawaban harus opsi skor 5"
        self.N = len(self.S)
        self.step = STEP_BASE
        self.build()
        while self.total < MIN_TOTAL and self.step < STEP_MAX:
            self.step = round(self.step + 0.25, 2); self.build()

    # ---------- bingkai ----------
    def frame(self, ctx, idx=None, sub=None):
        ctx.set_source_rgb(*BG); ctx.paint(); grid(ctx, BLUE, 0.06)
        lab = self.C['label']
        font(ctx, 30); lw = ctx.text_extents(lab).x_advance
        pill(ctx, lab, 60 + 24 + lw/2, 60, 30, BLUE, WHITE, padx=24, pady=14)
        if self.C.get('badge'):
            font(ctx, 30); bw = ctx.text_extents(self.C['badge']).x_advance
            pill(ctx, self.C['badge'], 60 + lw + 48 + 20 + 20 + bw/2, 60, 30, AMBER, NAVY, padx=20, pady=14)
        if idx is not None:
            end = 60 + lw + 48
            if self.C.get('badge'): end += 20 + bw + 40
            sx = max(W/2 + 40, end + 30 + 95)
            pill(ctx, f"SOAL {idx+1}/{self.N}", sx, 60, 32, NAVY, WHITE, padx=26, pady=14)
            text(ctx, sub or self.S[idx]['cat'], sx + 150, 71, 30, GREY, True, 'l')
        text(ctx, BRAND, W - 60, 72, 30, GREY, True, 'r')
        if idx is not None:
            bw = W - 120
            rrect(ctx, 60, H - 40, bw, 12, 6); ctx.set_source_rgba(*BLUE, 0.15); ctx.fill()
            rrect(ctx, 60, H - 40, bw*(idx + 1)/self.N, 12, 6); ctx.set_source_rgb(*BLUE); ctx.fill()

    # ---------- adegan ----------
    def make_intro(self):
        C, cats = self.C, [s['cat'] for s in self.S]
        per_row = 5 if self.N <= 10 else 6
        def f(ctx, t):
            self.frame(ctx)
            ctx.save(); a = pop(ctx, t, 0.2, W/2, 230); pill(ctx, C['sub'], W/2, 230, 34, NAVY, WHITE, alpha=a); ctx.restore()
            ctx.save(); a = pop(ctx, t, 0.6, W/2, 360); text(ctx, C['judul'], W/2, 390, 104, NAVY, True, 'c', a); ctx.restore()
            ctx.save(); a = pop(ctx, t, 1.0, W/2, 500)
            pill(ctx, "+ PEMBAHASAN TRIK CEPAT", W/2, 500, 60, AMBER, NAVY, padx=40, pady=22, alpha=a, rot=-0.02); ctx.restore()
            rows = math.ceil(self.N / per_row); colw = (W - 200) / per_row
            for i, c in enumerate(cats):
                col, row = i % per_row, i // per_row
                nrow = min(per_row, self.N - row*per_row)
                x = W/2 + (col - (nrow - 1)/2)*colw; y = 650 + row*80 - (rows - 2)*30
                ctx.save(); aa = pop(ctx, t, 2.0 + i*0.18, x, y, 0.3)
                pill(ctx, f"{i+1}. {c}", x, y, 26 if per_row == 5 else 22, BLUE if row % 2 == 0 else PINK, WHITE,
                     padx=16, pady=12, alpha=aa); ctx.restore()
            a = ease_out(prog(t, 4.6, 0.5))
            text(ctx, "Siapkan kertas & pena • Tiap soal ada waktu menjawab • Pause bila perlu", W/2, 930, 34, GREY, True, 'c', a)
            a = ease_out(prog(t, 7.0, 0.5))
            text(ctx, "Tulis skormu di kolom komentar!", W/2, 995, 40, BLUE, True, 'c', a)
        f.dur = 12.0
        f.ev = [(0.2, 'pop'), (0.6, 'pop'), (1.0, 'tada')] + [(2.0 + i*0.18, 'tick') for i in range(self.N)] + [(4.6, 'pop'), (7.0, 'ding')]
        return f

    def make_soal(self, i):
        S = self.S[i]; CD = 3.0; COUNT = count_for(S)
        def f(ctx, t):
            self.frame(ctx, i)
            p = ease_out(prog(t, 0, 0.5))
            rrect(ctx, 60, 130, 860, 640, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill_preserve()
            ctx.set_source_rgba(*BLUE, 0.25*p); ctx.set_line_width(3); ctx.stroke()
            if len(S['q']) < 40:
                text(ctx, S['q'].replace(" = ...", ""), 490, 420, 72, NAVY, True, 'c', p)
                text(ctx, "= ... ?", 490, 520, 60, BLUE, True, 'c', p)
            else:
                sz = 46 if len(S['q']) < 230 else (40 if len(S['q']) < 320 else 34)
                para(ctx, S['q'], 110, 220, sz, 760, NAVY, False, 1.45, p, 'l')
            for k, s in enumerate(S['opts']):
                y = 150 + k*125
                ctx.save(); a = pop(ctx, t, 0.6 + k*0.15, 1400, y + 50); opt_row(ctx, 980, y, 880, 105, LET[k], s, a); ctx.restore()
            if t > CD:
                rem = clamp(1 - (t - CD)/COUNT); n = max(0, math.ceil(COUNT - (t - CD)))
                ring(ctx, 490, 900, 72, rem, n)
                text(ctx, "Coba jawab!", 620, 890, 40, NAVY, True, 'l')
                text(ctx, "Pause kalau butuh waktu lebih", 620, 935, 28, GREY, True, 'l')
        f.dur = CD + COUNT + 0.6
        f.ev = [(0.0, 'whoosh')] + [(0.6 + k*0.15, 'pop') for k in range(5)] + [(CD + k, 'tick') for k in range(COUNT)]
        return f

    def make_bahas(self, i):
        S = self.S[i]; st0 = 1.6; n = len(S['steps']); G = self.step
        t_ans = st0 + n*G + 0.4
        tkp = 'scores' in S
        def f(ctx, t):
            self.frame(ctx, i, "Pembahasan")
            a = ease_out(prog(t, 0, 0.4))
            rrect(ctx, 60, 130, 760, 820, 28); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
            text(ctx, "PEMBAHASAN", 100, 190, 34, BLUE, True, 'l', a)
            if len(S['q']) < 40:
                text(ctx, S['q'], 440, 280, 52, NAVY, True, 'c', a)
            else:
                para(ctx, S['q'], 100, 245, 30 if len(S['q']) < 260 else 25, 680, NAVY, False, 1.4, a, 'l')
            ctx.save(); aa = pop(ctx, t, 0.6, 440, 590)
            font(ctx, 30); tw = ctx.text_extents("TRIK: " + S['trik']).x_advance
            pill(ctx, "TRIK: " + S['trik'], 440, 590, 30 if tw < 640 else 24, AMBER, NAVY, padx=24, pady=14, alpha=aa); ctx.restore()
            if tkp and t > t_ans:
                for k, sc in enumerate(S['scores']):
                    x = 150 + k*145
                    ctx.save(); aa = pop(ctx, t, t_ans + 0.1*k, x, 670, 0.3)
                    pill(ctx, f"{LET[k]} = {sc}", x, 670, 28, GREEN if sc == 5 else (BLUE if sc >= 3 else GREY), WHITE,
                         padx=16, pady=10, alpha=aa); ctx.restore()
            if t > t_ans:
                ctx.save(); aa = pop(ctx, t, t_ans, 440, 825, 0.5)
                rrect(ctx, 110, 725, 660, 200, 30); ctx.set_source_rgba(*GREEN, aa); ctx.fill()
                text(ctx, f"JAWABAN: {LET[S['ans']]}" + (" (skor 5)" if tkp else ""), 440, 800, 48, WHITE, True, 'c', aa)
                sz = 56; font(ctx, sz)
                while ctx.text_extents(S['res']).x_advance > 600 and sz > 28: sz -= 4; font(ctx, sz)
                text(ctx, S['res'], 440, 885, sz, WHITE, True, 'c', aa); ctx.restore()
            for k, (s, kind) in enumerate(S['steps']):
                st = st0 + k*G
                if t < st: continue
                hh = 125 if n <= 5 else 105; y = 150 + k*(hh + 25 if n <= 5 else hh + 16)
                ctx.save(); aa = pop(ctx, t, st, 1350, y + hh/2, 0.4)
                col = {'n': BLUE, 'k': AMBER, 'r': RED}[kind]
                fill = {'n': WHITE, 'k': (1, 0.97, 0.88), 'r': (1, 0.94, 0.94)}[kind]
                rrect(ctx, 880, y, 980, hh, 24); ctx.set_source_rgba(*fill, aa); ctx.fill_preserve()
                ctx.set_source_rgba(*col, aa); ctx.set_line_width(4); ctx.stroke()
                ctx.new_path(); ctx.arc(945, y + hh/2, 32, 0, 2*math.pi); ctx.set_source_rgba(*col, aa); ctx.fill()
                text(ctx, str(k + 1), 945, y + hh/2 + 13, 34, WHITE if kind != 'k' else NAVY, True, 'c', aa)
                sz = 36 if n <= 5 else 32
                lines = wrap(ctx, s, sz, 820, True)
                yy = y + hh/2 + sz*0.36 - (len(lines) - 1)*sz*0.58
                for j, ln in enumerate(lines): text(ctx, ln, 1000, yy + j*sz*1.16, sz, NAVY, True, 'l', aa)
                ctx.restore()
        f.dur = t_ans + 7.0
        f.ev = [(0.0, 'whoosh'), (0.6, 'pop')] + [(st0 + k*G, {'r': 'buzz', 'k': 'ding'}.get(S['steps'][k][1], 'pop')) for k in range(n)] + [(t_ans, 'tada')]
        return f

    def make_outro(self):
        keys = [LET[s['ans']] for s in self.S]
        per = min(self.N, 10); rows = math.ceil(self.N / per)
        def f(ctx, t):
            ctx.set_source_rgb(*BLUE); ctx.paint(); grid(ctx, (1, 1, 1), 0.06)
            p = ease_out(prog(t, 0, 0.5))
            text(ctx, f"Berapa skor kamu dari {self.N} soal?", W/2, 180 + 30*(1 - p), 64, WHITE, True, 'c', p)
            bs = 110 if rows == 1 else 90
            for k, l in enumerate(keys):
                r, c = k // per, k % per; nr = min(per, self.N - r*per)
                x = W/2 + (c - (nr - 1)/2)*150; y = 300 + r*(bs + 20)
                ctx.save(); a = pop(ctx, t, 0.8 + k*0.12, x, y + bs/2)
                rrect(ctx, x - bs/2, y, bs, bs, 20); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
                text(ctx, str(k + 1), x, y + bs*0.29, 24, GREY, True, 'c', a); text(ctx, l, x, y + bs*0.84, 50 if rows == 1 else 42, NAVY, True, 'c', a); ctx.restore()
            yb = 300 + rows*(bs + 20)
            a = ease_out(prog(t, 2.6, 0.4))
            text(ctx, "Kunci jawaban • tulis skormu di komentar!", W/2, yb + 40, 34, WHITE, False, 'c', a)
            items = ["Ribuan soal latihan SKD sesuai kisi-kisi terbaru", "Tryout CAT dengan sistem penilaian seperti asli",
                     "Pembahasan lengkap + trik cepat", "Modul materi TWK, TIU & TKP"]
            y0 = max(560, yb + 120)
            for k, s in enumerate(items):
                y = y0 + k*62
                ctx.save(); pop(ctx, t, 3.4 + k*0.3, 560, y); check(ctx, 560, y, 22, GREEN); ctx.restore()
                text(ctx, s, 600, y + 12, 34, WHITE, True, 'l', ease_out(prog(t, 3.4 + k*0.3, 0.3)))
            ctx.save(); a = pop(ctx, t, 5.0, W/2, 920, 0.5)
            pill(ctx, "Beli paket soal CPNS di fungsional.id", W/2, 920, 52, AMBER, NAVY, padx=50, pady=28, alpha=a,
                 scale=1 + 0.03*math.sin(max(0, t - 5.5)*5)); ctx.restore()
            a = ease_out(prog(t, 6.2, 0.4))
            text(ctx, "Like, subscribe & nyalakan lonceng untuk soal berikutnya!", W/2, 1025, 34, WHITE, False, 'c', a)
        f.dur = 15.0
        f.ev = [(0.0, 'whoosh')] + [(0.8 + k*0.12, 'tick') for k in range(self.N)] + [(3.4 + k*0.3, 'pop') for k in range(4)] + [(5.0, 'tada'), (6.2, 'ding')]
        return f

    def build(self):
        sc = [self.make_intro()]
        for i in range(self.N): sc += [self.make_soal(i), self.make_bahas(i)]
        sc.append(self.make_outro())
        self.scenes = sc
        self.total = sum(s.dur for s in sc)

    def chapters(self):
        mm = lambda x: f"{int(x//60)}:{int(x%60):02d}"
        out, t0 = ["0:00 Intro"], self.scenes[0].dur
        for i in range(self.N):
            out.append(f"{mm(t0)} Soal {i+1} – {self.S[i]['cat']}"); t0 += self.scenes[1 + 2*i].dur + self.scenes[2 + 2*i].dur
        out.append(f"{mm(t0)} Kunci Jawaban & Info Paket Soal")
        return out


def render_scene(args):
    name, k, path = args
    fn = VIDEO.scenes[k]
    n = int(round(fn.dur * FPS)); tmp = path[:-4] + ".tmp.mp4"
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp],
                          stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for fr in range(n):
        ctx = cairo.Context(surf); fn(ctx, fr / FPS); surf.flush(); pr.stdin.write(bytes(surf.get_data()))
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, path)
    return path


def still(fn, t, path):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); fn(cairo.Context(surf), t); surf.write_to_png(path)


VIDEO = None
if __name__ == '__main__':
    from cfgs_yt import Y
    mode, name = sys.argv[1], sys.argv[2]
    VIDEO = Video(Y[name])
    base = f'/home/claude/work/yt/{name}'; os.makedirs(base, exist_ok=True); os.chdir(base)
    tot = VIDEO.total
    if mode == 'info':
        print(f"{VIDEO.N} soal, jeda langkah {VIDEO.step} dtk, TOTAL {int(tot//60)}m{int(tot%60):02d}s")
        print("\n".join(VIDEO.chapters()))
        if tot < MIN_TOTAL: print("KURANG DARI 10,5 MENIT: tambah soal di cfgs_yt.py")
    elif mode == 'stills':
        os.makedirs('stills', exist_ok=True)
        picks = [(0, 11), (1, 12), (2, 60), (2 * VIDEO.N, 60), (len(VIDEO.scenes) - 1, 14)]
        picks += [(2*i + 2, 60) for i in range(VIDEO.N) if 'scores' in VIDEO.S[i]][:1]
        for k, tt in picks: still(VIDEO.scenes[k], min(tt, VIDEO.scenes[k].dur - 0.05), f'stills/{k:02d}.png')
        print("stills ->", base + '/stills')
    elif mode == 'all':
        if tot < MIN_TOTAL: sys.exit("Durasi < 10,5 menit: tambah soal di cfgs_yt.py")
        from multiprocessing import Pool
        os.makedirs('scenes', exist_ok=True)
        jobs = [(name, k, f'scenes/{k:02d}.mp4') for k in range(len(VIDEO.scenes)) if not os.path.exists(f'scenes/{k:02d}.mp4')]
        with Pool(max(1, min(4, os.cpu_count() or 2))) as p: p.map(render_scene, jobs)
        with open('scenes/list.txt', 'w') as f:
            for k in range(len(VIDEO.scenes)): f.write(f"file '{k:02d}.mp4'\n")
        t0 = 0; ev = []
        for s in VIDEO.scenes:
            ev += [(round(t0 + a, 3), e) for a, e in s.ev]; t0 += s.dur
        open('events.txt', 'w').write(repr((ev, t0)))
        subprocess.run(['python3', '/home/claude/work/audio.py'], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'scenes/list.txt', '-c', 'copy', 'video.mp4'], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'video.mp4', '-i', 'music.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                        '-shortest', f'{name}.mp4'], check=True)
        open('chapters.txt', 'w').write("\n".join(VIDEO.chapters()) + "\n")
        print("selesai:", f'{base}/{name}.mp4')
