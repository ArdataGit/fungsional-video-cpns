"""Video YouTube 16:9 gaya INFO REKRUTMEN + LATIHAN SOAL (non-CPNS, mis. Rekrutmen Pegawai BLUD rumah sakit).

Alur: beberapa adegan info (VO + teks layar: daftar, tabel, atau jadwal+statistik) -> soal + pembahasan
(sama dengan seri formasi) -> penutup: kunci jawaban + CTA fungsional.id + like/subscribe.

Pakai:  cd /home/claude/work/formasi
        python3 blud.py info   <nama>   # durasi, chapter, daftar narasi VO
        python3 blud.py stills <nama>   # PNG cek tata letak semua adegan info + soal 1 + penutup
        python3 blud.py all    <nama>   # render -> <nama>/<nama>.mp4 + chapters.txt
Isi di cfgs_blud.py -> B['<nama>'].  VO: aud/<nama>_a1.._aN.mp3 (adegan info), _q1.._qN.mp3 (soal), _tutup.mp3.
"""
import sys, os, math, subprocess
sys.path.insert(0, '/home/claude/work/formasi')
import formasi
from formasi import (FVid, vo_dur, seq, AUD, VO_LEAD, BLUE, AMBER, NAVY, WHITE, RED, GREEN, GREY,
                     prog, ease_out, text, wrap, rrect, pill, pop, check, _fix, LET)
import yt
from render import font

W, H = yt.W, yt.H


class BVid(FVid):
    def __init__(self, cfg, name):
        self.name = name
        cfg = dict(cfg, sub="", judul="")
        self.A = cfg['adegan']
        self.d_a = [vo_dur(f'{AUD}/{name}_a{k+1}.mp3', a['vo']) for k, a in enumerate(self.A)]
        self.d_tutup = vo_dur(f'{AUD}/{name}_tutup.mp3', cfg['n_tutup'])
        self.d_q = [vo_dur(f'{AUD}/{name}_q{i+1}.mp3', s.get('n_soal', s['q'])) for i, s in enumerate(cfg['soals'])]
        yt.Video.__init__(self, cfg)

    # ---------- adegan pembuka ----------
    def make_open(self, k):
        A = self.A[k]; d = self.d_a[k]
        T = seq(len(A['items']), 2.0, max(3.0, VO_LEAD + d - 3.0))
        def f(ctx, t):
            self.frame(ctx)
            ctx.save(); a = pop(ctx, t, 0.0, W/2, 190, 0.3); pill(ctx, "Halo, Sahabat Fungsional!", W/2, 190, 44, NAVY, WHITE, alpha=a); ctx.restore()
            a = ease_out(prog(t, 0.2, 0.4)); text(ctx, _fix(A['kicker']), W/2, 305, 40, BLUE, True, 'c', a)
            sz = 84; ls = wrap(ctx, _fix(A['title']), sz, 1700, True)
            ctx.save(); a = pop(ctx, t, 0.4, W/2, 420, 0.35)
            for j, ln in enumerate(ls): text(ctx, ln, W/2, 420 + j*sz*1.12, sz, NAVY, True, 'c', a)
            ctx.restore()
            y = 420 + len(ls)*sz*1.12 + 50
            for j, s in enumerate(A['items']):
                ctx.save(); a = pop(ctx, t, T[j], W/2, y, 0.35)
                if j == 0: pill(ctx, _fix(s), W/2, y, 50, AMBER, NAVY, padx=40, pady=22, alpha=a, rot=-0.015)
                else: text(ctx, _fix(s), W/2, y + 14, 38, GREY if j == len(A['items']) - 1 else NAVY, True, 'c', a)
                ctx.restore()
                y += 110 if j == 0 else 75
        f.dur = max(8.0, VO_LEAD + d + 1.2)
        f.ev = [(0.0, 'whoosh'), (0.0, 'pop'), (0.4, 'tada')] + [(x, 'pop') for x in T]
        f.vo = f'{AUD}/{self.name}_a{k+1}.mp3'
        return f

    # ---------- adegan info: daftar / tabel / jadwal+statistik ----------
    def make_info(self, k):
        A = self.A[k]; d = self.d_a[k]; kind = A.get('kind', 'list')
        rows = A.get('rows', []); items = A.get('items', [])
        n = len(rows) if kind == 'table' else len(items)
        T = seq(n, 1.6, max(2.5, VO_LEAD + d - 2.5))
        def head(ctx, t):
            self.frame(ctx)
            a = ease_out(prog(t, 0, 0.4))
            font(ctx, 28); kw = ctx.text_extents(_fix(A['kicker'])).x_advance
            pill(ctx, _fix(A['kicker']), 60 + 22 + kw/2, 175, 28, NAVY, WHITE, padx=22, pady=12, alpha=a)
            text(ctx, _fix(A['title']), 60, 280, 64, NAVY, True, 'l', a)
        def f(ctx, t):
            head(ctx, t)
            p = ease_out(prog(t, 0.3, 0.5))
            if kind == 'table':
                cols = A['cols']; xs = [110, 1000, 1700]; rh = 56; y0 = 330
                rrect(ctx, 60, y0, W - 120, rh*(len(rows) + 1) + 30, 24); ctx.set_source_rgba(1, 1, 1, p); ctx.fill()
                rrect(ctx, 60, y0, W - 120, rh + 14, 24); ctx.set_source_rgba(*BLUE, p); ctx.fill()
                for c, h in enumerate(cols): text(ctx, _fix(h).upper(), xs[c], y0 + 52, 28, WHITE, True, 'c' if c == 2 else 'l', p)
                for r, row in enumerate(rows):
                    a = ease_out(prog(t, T[r], 0.35)); y = y0 + rh + 14 + r*rh
                    if r % 2: ctx.rectangle(60, y, W - 120, rh); ctx.set_source_rgba(*BLUE, 0.05*a); ctx.fill()
                    hl = r == 0
                    for c, v in enumerate(row):
                        text(ctx, _fix(str(v)), xs[c], y + 39, 32, BLUE if (hl and c == 2) else NAVY, c != 1, 'c' if c == 2 else 'l', a)
                return
            if kind == 'stat':
                L = A['stat']
                rrect(ctx, 60, 330, 980, 640, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill()
                y = 400
                for j, s in enumerate(items):
                    a = ease_out(prog(t, T[j], 0.35))
                    ctx.save(); pop(ctx, t, T[j], 115, y, 0.3); ctx.new_path(); ctx.arc(115, y, 14, 0, 2*math.pi); ctx.set_source_rgba(*BLUE, a); ctx.fill(); ctx.restore()
                    for jj, ln in enumerate(wrap(ctx, _fix(s), 36, 840, True)[:2]): text(ctx, ln, 150, y + 13 + jj*44, 36, NAVY, True, 'l', a)
                    y += 100
                ts = L['at']
                ctx.save(); a = pop(ctx, t, ts, 1470, 640, 0.5)
                rrect(ctx, 1100, 330, 760, 640, 28); ctx.set_source_rgba(*NAVY, a); ctx.fill()
                text(ctx, _fix(L['top']), 1480, 420, 34, (0.75, 0.82, 1.0), True, 'c', a)
                text(ctx, _fix(L['big1']), 1300, 570, 110, WHITE, True, 'c', a)
                text(ctx, "»", 1480, 560, 80, AMBER, True, 'c', a)
                text(ctx, _fix(L['big2']), 1660, 570, 110, AMBER, True, 'c', a)
                text(ctx, _fix(L['l1']), 1300, 630, 30, (0.75, 0.82, 1.0), True, 'c', a)
                text(ctx, _fix(L['l2']), 1660, 630, 30, (0.75, 0.82, 1.0), True, 'c', a)
                ctx.restore()
                ctx.save(); a = pop(ctx, t, ts + 1.2, 1480, 800, 0.4)
                pill(ctx, _fix(L['badge']), 1480, 800, 44, RED, WHITE, padx=34, pady=20, alpha=a, rot=-0.02); ctx.restore()
                a = ease_out(prog(t, ts + 2.0, 0.4)); text(ctx, _fix(L['note']), 1480, 920, 26, (0.75, 0.82, 1.0), False, 'c', a)
                return
            # list
            rrect(ctx, 60, 330, W - 120, 650, 28); ctx.set_source_rgba(1, 1, 1, p); ctx.fill()
            gap = min(120, 600 / max(1, n)); y = 330 + (650 - gap*n)/2 + gap/2
            for j, s in enumerate(items):
                warn = s.startswith('!'); s = _fix(s.lstrip('!'))
                ctx.save(); a = pop(ctx, t, T[j], 140, y, 0.3)
                if warn:
                    ctx.new_path(); ctx.arc(140, y, 24, 0, 2*math.pi); ctx.set_source_rgba(*AMBER, a); ctx.fill()
                    text(ctx, "!", 140, y + 14, 36, NAVY, True, 'c', a)
                else: check(ctx, 140, y, 24, GREEN)
                ctx.restore()
                a = ease_out(prog(t, T[j], 0.35))
                sz = 42; font(ctx, sz)
                while ctx.text_extents(s).x_advance > 1580 and sz > 30: sz -= 2; font(ctx, sz)
                text(ctx, s, 190, y + sz*0.36, sz, NAVY, True, 'l', a)
                y += gap
        f.dur = max(8.0, VO_LEAD + d + 1.5)
        f.ev = [(0.0, 'whoosh'), (0.0, 'pop')] + [(x, 'pop') for x in T]
        if kind == 'stat': f.ev += [(A['stat']['at'], 'tada'), (A['stat']['at'] + 1.2, 'buzz')]
        f.vo = f'{AUD}/{self.name}_a{k+1}.mp3'
        return f

    # ---------- penutup ----------
    def make_outro(self):
        C = self.C; keys = [LET[s['ans']] for s in self.S]
        def f(ctx, t):
            ctx.set_source_rgb(*BLUE); ctx.paint(); yt.grid(ctx, (1, 1, 1), 0.06)
            p = ease_out(prog(t, 0, 0.5))
            text(ctx, f"Berapa skor kamu dari {self.N} soal?", W/2, 150 + 30*(1 - p), 56, WHITE, True, 'c', p)
            bs = 96
            for k, l in enumerate(keys):
                x = W/2 + (k - (self.N - 1)/2)*140; y = 220
                ctx.save(); a = pop(ctx, t, 0.8 + k*0.1, x, y + bs/2)
                rrect(ctx, x - bs/2, y, bs, bs, 18); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
                text(ctx, str(k + 1), x, y + bs*0.3, 22, GREY, True, 'c', a); text(ctx, l, x, y + bs*0.84, 44, NAVY, True, 'c', a); ctx.restore()
            yb = 430
            a = ease_out(prog(t, 2.4, 0.4))
            text(ctx, _fix(C['cta_title']), W/2, yb, 46, WHITE, True, 'c', a)
            for k, s in enumerate(C['cta_items']):
                x = 250 + (k % 2)*790; y = yb + 90 + (k // 2)*70
                ctx.save(); pop(ctx, t, 3.0 + k*0.3, x, y); check(ctx, x, y, 22, GREEN); ctx.restore()
                text(ctx, _fix(s), x + 40, y + 12, 34, WHITE, True, 'l', ease_out(prog(t, 3.0 + k*0.3, 0.3)))
            ctx.save(); a = pop(ctx, t, 4.6, W/2, 790, 0.5)
            pill(ctx, "Dapatkan di fungsional.id", W/2, 790, 54, AMBER, NAVY, padx=50, pady=28, alpha=a,
                 scale=1 + 0.03*math.sin(max(0, t - 5.1)*5)); ctx.restore()
            a = ease_out(prog(t, 5.6, 0.4))
            text(ctx, _fix(C['cta_footer']), W/2, 920, 34, WHITE, True, 'c', a)
            if C.get('sumber'): text(ctx, _fix(C['sumber']), W/2, 1010, 26, (0.85, 0.9, 1.0), False, 'c', a)
        f.dur = max(14.0, VO_LEAD + self.d_tutup + 1.5)
        f.ev = [(0.0, 'whoosh')] + [(0.8 + k*0.1, 'tick') for k in range(self.N)] + [(3.0 + k*0.3, 'pop') for k in range(4)] + [(4.6, 'tada'), (5.6, 'ding')]
        f.vo = f'{AUD}/{self.name}_tutup.mp3'
        return f

    def build(self):
        sc = [self.make_open(0) if self.A[0].get('kind') == 'open' else self.make_info(0)]
        sc += [self.make_info(k) for k in range(1, len(self.A))]
        self.n_info = len(sc)
        for i in range(self.N): sc += [self.make_soal(i), self.make_bahas(i)]
        sc.append(self.make_outro())
        self.scenes = sc
        self.total = sum(s.dur for s in sc)

    def chapters(self):
        mm = lambda x: f"{int(x//60)}:{int(x%60):02d}"
        out, t0 = [], 0.0
        for k, A in enumerate(self.A):
            out.append(f"{mm(t0)} {A['chapter']}"); t0 += self.scenes[k].dur
        for i in range(self.N):
            out.append(f"{mm(t0)} Soal {i+1} – {self.S[i]['cat']}")
            t0 += self.scenes[self.n_info + 2*i].dur + self.scenes[self.n_info + 2*i + 1].dur
        out.append(f"{mm(t0)} Kunci Jawaban & Penutup")
        return out


def narasi(cfg, name):
    out = [(f'{name}_a{k+1}', a['vo']) for k, a in enumerate(cfg['adegan'])]
    out += [(f'{name}_q{i+1}', s.get('n_soal', s['q'])) for i, s in enumerate(cfg['soals'])]
    out.append((f'{name}_tutup', cfg['n_tutup']))
    return out


if __name__ == '__main__':
    from cfgs_blud import B
    mode, name = sys.argv[1], sys.argv[2]
    cfg = B[name]
    V = BVid(cfg, name); SC = V.scenes
    formasi.SC, formasi.SIZE = SC, (W, H)
    base = f'/home/claude/work/formasi/{name}'; os.makedirs(base, exist_ok=True); os.makedirs(AUD, exist_ok=True); os.chdir(base)
    tot = sum(s.dur for s in SC)
    if mode == 'info':
        print(f"yt | {len(cfg['adegan'])} adegan info + {V.N} soal | TOTAL {int(tot//60)}m{int(tot%60):02d}s")
        print("\n".join(V.chapters()))
        if tot < yt.MIN_TOTAL: print("KURANG DARI 10,5 MENIT")
        n_ch = 0
        for k, s in narasi(cfg, name):
            n_ch += len(s); print(f"  {k}.mp3 {'(ada)' if os.path.exists(f'{AUD}/{k}.mp3') else '(BELUM)'}: {s}")
        print("Total karakter VO:", n_ch)
    elif mode == 'stills':
        os.makedirs('stills', exist_ok=True)
        for k in list(range(V.n_info)) + [V.n_info, V.n_info + 1, len(SC) - 1]:
            formasi.still(SC[k], SC[k].dur - 0.3, f'stills/{k:02d}.png')
        print("stills ->", base + '/stills')
    elif mode == 'all':
        if tot < yt.MIN_TOTAL: sys.exit("Durasi < 10,5 menit")
        from multiprocessing import Pool
        os.makedirs('scenes', exist_ok=True)
        jobs = [(k, f'scenes/{k:02d}.mp4') for k in range(len(SC)) if not os.path.exists(f'scenes/{k:02d}.mp4')]
        with Pool(max(1, min(4, os.cpu_count() or 2))) as p: p.map(formasi.render_one, jobs)
        with open('scenes/list.txt', 'w') as fh:
            for k in range(len(SC)): fh.write(f"file '{k:02d}.mp4'\n")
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
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '3.5', '-i', f'{name}.mp4', '-frames:v', '1', '-q:v', '2', 'thumb.jpg'], check=True)
        open('chapters.txt', 'w').write("\n".join(V.chapters()) + "\n")
        print("selesai:", f'{base}/{name}.mp4', f"({int(tot//60)}m{int(tot%60):02d}s, VO {len(vos)} file)")
