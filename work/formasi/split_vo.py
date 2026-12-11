"""Potong SATU file VO (mis. hasil Gemini TTS di AI Studio) menjadi klip per adegan seri formasi.

Naskah satu blok harus berurutan: pembuka -> "Soal pertama ..." s.d. "Soal terakhir ..." -> penutup yang diawali "Nah".
Titik potong dicari dari transkrip (faster-whisper, model small) pada kata "Soal" + (pertama/kedua/.../ke N/terakhir)
dan kata "Nah" terakhir.

Pakai:  pip install --break-system-packages faster-whisper
        python3 split_vo.py <file_audio> <nama_video> <jumlah_soal>
Hasil:  /home/claude/work/formasi/aud/<nama>_buka.mp3, _q1.._qN.mp3, _tutup.mp3 (file lama dicadangkan ke aud/backup/)
Lalu:   python3 formasi.py all <nama>
"""
import sys, os, re, shutil, subprocess
import numpy as np

src, name, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
AUD = '/home/claude/work/formasi/aud'
from faster_whisper import WhisperModel

pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                     capture_output=True, check=True).stdout
a = np.frombuffer(pcm, dtype=np.float32)
segs, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(a, language='id', word_timestamps=True)
W = [(w.start, w.end, w.word) for s in segs for w in s.words]

clean = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
ok = {'pertama', 'kedua', 'ketiga', 'keempat', 'kelima', 'keenam', 'ketujuh', 'kedelapan', 'kesembilan', 'kesepuluh', 'ke', 'terakhir'}
starts = [i for i, (s, e, w) in enumerate(W) if clean(w) == 'soal' and i + 1 < len(W) and clean(W[i + 1][2]) in ok]
cuts = [round((W[i - 1][1] + W[i][0]) / 2, 2) for i in starts]
nah = [i for i, (s, e, w) in enumerate(W) if clean(w) == 'nah']
if nah: cuts.append(round((W[nah[-1] - 1][1] + W[nah[-1]][0]) / 2, 2))
print('titik potong:', cuts)
if len(cuts) != n + 1:
    sys.exit(f'Ketemu {len(cuts)} titik potong, butuh {n + 1}. Cek transkrip/naskah (kata "Soal ..." dan "Nah").')

os.makedirs(f'{AUD}/backup', exist_ok=True)
names = ['buka'] + [f'q{i}' for i in range(1, n + 1)] + ['tutup']
bounds = [0] + cuts + [None]
for k, nm in enumerate(names):
    f = f'{AUD}/{name}_{nm}.mp3'
    if os.path.exists(f): shutil.copy(f, f'{AUD}/backup/')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-ss', str(bounds[k])]
    if bounds[k + 1] is not None: cmd += ['-to', str(bounds[k + 1])]
    cmd += ['-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16',
            '-ar', '44100', '-b:a', '192k', f]
    subprocess.run(cmd, check=True)
    print('ok', f)
