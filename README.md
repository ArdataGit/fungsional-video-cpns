# fungsional-video-cpns

Generator video pembahasan soal CPNS untuk fungsional.id: versi **Short** (9:16, 1080x1920, ±2 menit) dan versi **YouTube panjang** (16:9, 1920x1080, minimal 10 menit, lihat bagian bawah). Faceless, animasi, musik + SFX prosedural, voice-over ElevenLabs.

## Alur (satu video)
1. Tambah entri di `work/batch/cfgs.py` -> `V['nama'] = dict(...)` (contoh: 4 entri yang ada).
2. Buat 3 narasi mp3 per video dengan ElevenLabs voice **Nara** (`kpuGiOkiaFKT5KG9iFbD`), model `eleven_v4`, `generations_count 1`, maksimal 3 generasi sekaligus (±50% gagal bila paralel; ulang yang gagal):
   - A = `n_hook` + `n_soal`; B = `intro` + narasi tiap item + `n_ans`; C = `n_trik` + CTA.
   - Simpan sebagai `/home/claude/work/batch/aud/<nama>_A.mp3`, `_B.mp3`, `_C.mp3`.
   - Tulis "CPNS"/"ASN" biasa (bukan dieja), "fungsional titik id" di narasi.
3. `bash setup.sh`, lalu `cd /home/claude/work/batch && python3 gen.py render <nama> && python3 gen.py mix <nama>` -> `/home/claude/work/batch/<nama>/<nama>.mp4`.
4. Unggah: Zernio `media_get_media_presigned_url` + curl PUT -> `posts_create`.

## Aturan gaya (wajib)
- Struktur: hook (tampil penuh sebelum detik ke-1) -> soal + hitung mundur maks 15 dtk -> pembahasan -> trik cepat -> CTA.
- CTA: ajak beli paket soal CPNS di fungsional.id, TANPA harga. Pakai kata "Soal CPNS", bukan "SKB".
- Soal HOTS buatan sendiri, nama fiktif. TKP: studi kasus, tiap opsi punya skor 1-5, jawaban = skor 5.
- Hanya karakter yang didukung font Poppins (hindari tanda panah/centang unicode; pakai » dan ASCII).
- Konten di tengah layar (offset DY=170 di tmpl).

## Caption (wajib, dua versi)
- Panjang SEO (`cap` + `tags`) untuk TikTok dan Facebook.
- Pendek untuk YouTube Short: judul <=100 karakter (`yt`) + deskripsi singkat + `#Shorts` + hashtag.

## Jadwal tayang (WIB)
05.00, 10.00, 15.00, 18.30. Per hari: TIU x2, TWK x1, TKP x1. Selang minimal 45 menit antar postingan.
- TikTok (akun fungsionalindonesia, Zernio id 6b0ea65fcf1de181bf770ad0) dan YouTube Short (fungsionalasn, 6b0ea4bc72553f102b34f97e) lewat **Zernio** (`schedule_minutes`).
- Fanspage Facebook "Fungsional Indonesia - CAT CPNS Ujikom Rekrumen" (Tebar id ad94ed82-da14-4ff7-81de-c8a4d9a5faef) lewat **Tebar** `create_post`: `media_urls` = URL publik media.zernio.com, `facebook.video_as = "video"` (video >90 dtk, bukan Reel), `scheduled_at`.
- Instagram @fungsional.id (Tebar id ed4586c4-06a6-4f6a-a64f-c30db32ba8e1) lewat **Tebar** `create_post` bersama akun Facebook: video tunggal otomatis menjadi Reel; opsi `instagram: {"share_to_feed": true, "thumb_offset_ms": 1500}`; caption panjang yang sama (maks 2200 karakter, maks 30 hashtag).
- Tidak bisa diotomatisasi: Story TikTok, opsi "tampilkan beranda" Facebook.

## Sumber ide
Sheet Drive "Daftar Ide Video Singkat Soal SKD CPNS 2026 (HOTS)". Ide terpakai dicatat di `IDEAS_USED.md`; cek juga judul di Zernio `posts_list` agar tidak dobel.

## Referensi tampilan
Gambar `referensi/analitis_contoh.jpg` (TIU) dan `referensi/tkp_contoh.jpg` (TKP, dengan pil skor) menunjukkan urutan adegan yang benar: hook, soal + hitung mundur, pembahasan, trik cepat, CTA. Gaya visual ditentukan sepenuhnya oleh kode di `work/` (jangan diubah); tugas harian hanya mengisi teks di `cfgs.py`. Jaga panjang teks: judul hook maks ±22 karakter, tiap baris pembahasan maks ±50 karakter, 5-6 item pembahasan, 2-4 kartu trik.

## Soal figural (gambar)
Untuk ide figural (Penalaran Matriks, Serial & Analogi Gambar) tambahkan kunci `fig` di entri `cfgs.py`; `qtext` diisi kalimat perintah singkat (1 baris), `opts` diisi placeholder `[('A','-'),...,('E','-')]`, `ans` tetap huruf jawaban.
- `fig=dict(kind='matrix', cells=[8 sel], opts=[5 pilihan])` untuk matriks 3x3 (sel ke-9 otomatis tanda tanya).
- `fig=dict(kind='series', cells=[4-5 sel], opts=[5 pilihan])` untuk serial gambar (sel terakhir otomatis tanda tanya).
- Satu sel = `(bentuk, warna, rotasi_derajat, jumlah)` atau `(..., False)` untuk garis tanpa isi.
  Bentuk: circle, square, tri, diamond, plus, star, arrow. Warna: BLUE, PINK, GREEN, RED, AMBER, NAVY, GREY. Jumlah 1-3.
- Contoh jadi: kunci `samplefig` (matriks) dan `sampleser` (serial) di `cfgs.py`. Pembahasan tetap berupa baris teks (`items`) yang menyebut pola baris/kolom/rotasi; jawaban benar otomatis ditampilkan di kotak hijau.
- Rancang pola yang tegas dan hanya SATU opsi yang benar; hindari pola ambigu.

## Seri INFO (berita CPNS) — `work/info/`
Template gaya berita untuk video info resmi (bukan soal): latar navy dengan garis bergerak, label merah "INFO CPNS" berkedip, ticker "TERKINI" berjalan di bawah, sumber dicantumkan.
- `news.py`: 7 adegan (hook angka » rincian » sebaran » jadwal » tahapan » persiapan » CTA). Ganti teks/angka di tiap fungsi `s1..s7` dan `TICK`; waktu muncul tiap elemen disamakan dengan timestamp kata dari voice over.
- Voice over: ElevenLabs voice **Rudolf Dethu** (`wsRnoo4tH74gfS12wcqx`, pria Indonesia, gaya berita), model `eleven_v4`, satu narasi per adegan, simpan `vo/vo<i>.mp3`, durasi ke `vo_durs.json` (adegan tanpa VO = 0).
- Render: `python3 news.py scene <i>` (i=0..6) » gabung concat » `audio.py` (musik+SFX dari events) » mix VO dengan adelay per adegan (+0.3 dtk).
- CTA: "Lagi siapin diri untuk formasi [instansi]? Belajar langsung bareng Tim ASN [instansi]. Kunjungi www.fungsional.id".
- Contoh pertama: CPNS Kemdiktisaintek 2026 (10.456 formasi), tayang 2 Des 2026 di TikTok, YouTube Short, IG @fungsional.id.

## Versi YouTube panjang (16:9) — `work/yt/`
Satu video berisi BEBERAPA soal sampai total **minimal 10 menit** (±1 menit per soal, jadi biasanya 10-12 soal). Gaya, warna, musik + SFX, dan CTA sama dengan versi Short.
- Struktur: intro (judul + daftar topik) » tiap soal: soal + hitung mundur (sesuai waktu baca, maks 15 dtk) » pembahasan 5 langkah (biru biasa, kuning kunci, merah jebakan) + trik + kotak jawaban hijau » outro: kunci jawaban semua soal + CTA beli paket soal CPNS di fungsional.id (tanpa harga) + ajakan like/subscribe.
- Isi soal di `work/yt/cfgs_yt.py` -> `Y['nama'] = dict(label, badge, sub, judul, soals=[...], yt_title, yt_desc, cap, tags)`. Format soal & contoh lengkap: `Y['contoh_tiu10']` (sudah tayang 2 Des 2026, jangan dipakai ulang). Satu video boleh satu materi (TIU/TWK/TKP) atau campuran SKD (label "SKD CPNS 2026").
- TKP: tambah `scores=[...]` (skor 1-5 tiap opsi, jawaban = skor 5); skor tampil sebagai pil di pembahasan.
- Soal figural belum didukung di versi ini; pakai soal teks.
- Jalankan: `bash setup.sh`, lalu `cd /home/claude/work/yt && python3 yt.py info <nama>` (cek durasi + chapter) » `python3 yt.py stills <nama>` (cek tata letak) » `python3 yt.py all <nama>` -> `/home/claude/work/yt/<nama>/<nama>.mp4` + `chapters.txt`. Render ±10 menit untuk 10 soal.
- Durasi < 10,5 menit ditolak otomatis (jeda pembahasan dipanjangkan dulu sampai 8 dtk/langkah); kalau masih kurang, tambah soal.
- Tanpa voice over (musik + SFX saja), kecuali diminta.
- Caption: judul YouTube <=100 karakter (`yt_title`), deskripsi + **chapter dari `chapters.txt`** + hashtag; plus caption panjang SEO untuk IG/FB/TikTok (`cap` + `tags`).
- Unggah: YouTube channel fungsionalasn lewat Zernio (`posts_create`, akun 6b0ea4bc72553f102b34f97e) sebagai video biasa (bukan #Shorts). File >25 MB: unggah lewat presigned URL seperti biasa. Thumbnail 1280x720 boleh dibuat dari still intro.
- Soal tidak boleh sama dengan yang sudah tayang (cek `IDEAS_USED.md` dan `posts_list`); catat topik video panjang di `IDEAS_USED.md` dengan awalan "YT:".

## Seri SOAL PER FORMASI CPNS 2026-2027 — `work/formasi/`
Input dari Ardi: **topik formasi + platform** (`short` = 9:16, 1 soal; `yt` = 16:9, beberapa soal, minimal 10 menit). Soal = **teknis formasi** (HOTS, label "Soal CPNS", bukan SKB).
- Alur video: (1) sapaan "Halo, Sahabat Fungsional!" + penjelasan singkat formasi (pendidikan, penempatan, 3-4 tugas utama) » (2) pembahasan soal (soal + hitung mundur » pembahasan 5 langkah + trik + jawaban) » (3) penutup + CTA "ratusan soal + pembahasan terbaru Soal CPNS formasi [X]" di fungsional.id (tanpa harga). YouTube menambah kunci jawaban semua soal di penutup.
- Info formasi: riset umum dari topik yang diberikan (tugas jabatan, kualifikasi pendidikan dari sumber resmi KemenPAN-RB/BKN/instansi pembina). Jangan sebut angka formasi/jadwal kecuali sudah resmi.
- Isi `work/formasi/cfgs_formasi.py` -> `F['nama']` (format & contoh: `contoh_prakom_short`). Nama file: `<formasi>_<short|yt>_<tanggal>`.
- VO hemat (ElevenLabs voice Nara, sama seperti seri pendek): hanya `_buka` (sapaan + formasi), `_q1.._qN` (baca teks soal saja, opsi TIDAK dibaca), `_tutup` (CTA). Pembahasan tanpa VO (teks + SFX). `python3 formasi.py info <nama>` mencetak semua narasi + total karakter. Simpan mp3 ke `/home/claude/work/formasi/aud/<nama>_buka.mp3` dst. Short ±750 karakter, YouTube ±3.000-4.000 karakter.
- Render: `bash setup.sh`; `cd /home/claude/work/formasi && python3 formasi.py info <nama>` » `stills <nama>` » `all <nama>` -> `<nama>/<nama>.mp4` (+ `chapters.txt` untuk YouTube). Hitung mundur mulai setelah VO soal selesai.
- Durasi: short ±1,5-2 menit; YouTube ±70 dtk/soal dengan VO, jadi 9-11 soal untuk >= 10,5 menit (kurang dari itu ditolak).
- Caption wajib dua versi seperti seri lain; YouTube panjang: judul <=100 karakter + deskripsi + chapter + hashtag, diunggah sebagai video biasa (bukan #Shorts).
- Catat formasi + topik soal yang sudah dibuat di `IDEAS_USED.md` dengan awalan "FORMASI:" agar tidak dobel.

## Seri INFO REKRUTMEN + LATIHAN SOAL (non-CPNS, mis. BLUD rumah sakit) — `work/formasi/blud.py`
Video YouTube 16:9 gaya berita + latihan soal, untuk rekrutmen di luar SSCASN (pegawai BLUD, rumah sakit daerah, dsb.). Gaya visual sama dengan seri formasi.
- Isi `work/formasi/cfgs_blud.py` -> `B['nama']`: `label`, `badge`, `adegan` (kind `open` | `list` | `table` | `stat`, tiap adegan punya `vo`), `soals` (format seri formasi), `n_tutup`, `cta_*`, `sumber`. Contoh: `blud_rsud_kawali_yt_20261208`.
- VO voice Nara: `aud/<nama>_a1.._aN.mp3` (adegan info), `_q1.._qN.mp3` (teks soal saja), `_tutup.mp3`.
- `cd /home/claude/work/formasi && python3 blud.py info|stills|all <nama>` -> `<nama>/<nama>.mp4` + `chapters.txt`. Minimal 10,5 menit.
- Label JANGAN pakai "Soal CPNS"; CTA tetap fungsional.id tanpa harga. Catat di `IDEAS_USED.md` dengan awalan "INFO+SOAL:".

### VO satu file (Gemini TTS dari AI Studio / rekaman) untuk seri formasi
- Ardi lebih suka gaya ngobrol santai, hangat, kalem — TIDAK baku, tetapi sapaan tetap "Anda" (bukan "kamu"). Nomor soal ikut dibacakan ("Soal pertama ...", "Soal terakhir nih ...").
- Beri Ardi naskah satu blok (pembuka » tiap soal » penutup diawali "Nah, gimana? ...") + style instruction Gemini TTS; ia generate satu file audio.
- Potong otomatis: `python3 split_vo.py <audio> <nama> <jumlah_soal>` (faster-whisper "small", cari kata "Soal ..." dan "Nah"), lalu `python3 formasi.py all <nama>`.
