# -*- coding: utf-8 -*-
"""Narasi A/B/C video pendek lewat Gemini TTS (pengganti ElevenLabs).
Pakai: GEMINI_API_KEY=... python3 tts_gemini.py <nama_cfg> [<nama_cfg> ...] [--dry] [--out DIR]
Keluaran: aud/<nama>_A.mp3, _B.mp3, _C.mp3 (A = n_hook+n_soal; B = intro+item+n_ans; C = n_trik+CTA).
Free tier: 10 permintaan/menit -> jeda otomatis + ulang saat 429. Key JANGAN ditulis di repo."""
import os, sys, json, base64, subprocess, time, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfgs import V, CTA
MODEL = 'gemini-2.5-flash-preview-tts'; VOICE = 'Kore'
STYLE = "Bacakan dengan bahasa Indonesia, nada ramah, jelas, tempo sedang, seperti pengajar muda: "
args = [a for a in sys.argv[1:] if not a.startswith('--')]
dry = '--dry' in sys.argv
out = '/home/claude/work/batch/aud'
if '--out' in sys.argv: out = sys.argv[sys.argv.index('--out') + 1]; args.remove(out)
def texts(P):
    return dict(A=P['n_hook'] + " " + P['n_soal'],
                B=" ".join([P['intro']] + [i[4] for i in P['items']] + [P['n_ans']]),
                C=" ".join(P['n_trik']) + " " + CTA)
def tts(text, path):
    key = os.environ['GEMINI_API_KEY']
    body = {"contents": [{"parts": [{"text": STYLE + text}]}], "generationConfig": {"responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    for a in range(6):
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
              json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180))
            d = base64.b64decode(r['candidates'][0]['content']['parts'][0]['inlineData']['data'])
            open(path + '.pcm', 'wb').write(d)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', path + '.pcm', path], check=True)
            os.remove(path + '.pcm'); return len(d) / 48000
        except Exception as e:
            print('ulang', path, str(e)[:80]); time.sleep(20)
    raise SystemExit('gagal: ' + path)
os.makedirs(out, exist_ok=True)
for n in args:
    for k, t in texts(V[n]).items():
        p = f'{out}/{n}_{k}.mp3'
        if dry: print(p, len(t)); continue
        if os.path.exists(p): continue
        print(p, round(tts(t, p), 1), 'detik'); time.sleep(7)
