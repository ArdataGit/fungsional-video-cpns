# -*- coding: utf-8 -*-
"""Seri SOAL PER FORMASI CPNS 2026-2027. Satu entri = satu video.

Kunci entri:
  platform : 'short' (9:16, tepat 1 soal) atau 'yt' (16:9, beberapa soal sampai >= 10,5 menit, biasanya 10-12 soal)
  formasi  : nama jabatan lengkap, mis. "Pranata Komputer Ahli Pertama"
  singkat  : nama pendek untuk label & CTA, mis. "Pranata Komputer"
  info     : dict(pendidikan="...", instansi="...", tugas=[3-4 tugas utama, maks ±60 karakter])  <- riset umum dari topik Ardi
  n_buka   : VO sapaan + penjelasan singkat formasi (±20-30 dtk), WAJIB diawali "Halo, Sahabat Fungsional!"
  n_tutup  : VO penutup + CTA (±10 dtk): ratusan soal + pembahasan terbaru formasi tsb di "fungsional titik id"
  soals    : format sama dengan work/yt/cfgs_yt.py (cat, q, opts[5], ans, trik, steps[5], res, scores untuk soal situasional)
             + n_soal (opsional): teks soal versi dibaca VO (angka/singkatan ditulis supaya enak dibaca). Opsi TIDAK dibaca.
  short    : yt (judul <=100 karakter + #Shorts), cap (caption panjang SEO), tags
  yt       : yt_title (<=100), yt_desc, cap, tags
"""
F = {}

# Contoh format (uji tampilan, belum tayang)
F['contoh_prakom_short'] = dict(
    platform='short', formasi="Pranata Komputer Ahli Pertama", singkat="Pranata Komputer",
    info=dict(pendidikan="S1/D4 Informatika, Ilmu Komputer, Sistem Informasi, atau sejenis",
              instansi="Instansi pusat & pemerintah daerah",
              tugas=["Mengelola sistem informasi & aplikasi instansi", "Menjaga jaringan, server & keamanan data",
                     "Mendukung layanan digital (SPBE) instansi"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Pranata Komputer Ahli Pertama. "
           "Formasi ini untuk lulusan S1 informatika, ilmu komputer, atau sistem informasi, dan ditempatkan di instansi pusat maupun daerah. "
           "Tugasnya mengelola sistem informasi, menjaga jaringan dan keamanan data, serta mendukung layanan digital instansi. Yuk, langsung ke soalnya!",
    n_tutup="Mau latihan ratusan soal C P N S formasi Pranata Komputer lengkap dengan pembahasan terbaru? Dapatkan di fungsional titik id. Follow untuk soal formasi lainnya!",
    soals=[dict(cat="Keamanan Informasi",
        q="Server aplikasi layanan publik di instansi Anda tiba-tiba lambat. Log menunjukkan ribuan permintaan login gagal "
          "dari banyak alamat IP berbeda dalam 10 menit terakhir. Langkah pertama yang paling tepat adalah ...",
        n_soal="Server aplikasi layanan publik di instansi Anda tiba-tiba lambat. Log menunjukkan ribuan permintaan login gagal "
               "dari banyak alamat I P berbeda dalam sepuluh menit terakhir. Langkah pertama yang paling tepat adalah apa?",
        opts=["Mematikan server sampai serangan berhenti", "Menerapkan rate limiting & blokir sementara IP mencurigakan, lalu pantau log",
              "Mengganti seluruh kata sandi pengguna saat itu juga", "Menambah kapasitas RAM server", "Menunggu laporan pengguna terlebih dahulu"],
        ans=1, trik="Tahan serangan dulu, layanan tetap jalan",
        steps=[("Pola: banyak IP + login gagal massal » brute force/DDoS", 'k'),
               ("Mematikan server » layanan publik ikut lumpuh", 'r'),
               ("Tambah RAM » tidak menghentikan serangan", 'r'),
               ("Rate limiting + blokir IP » serangan tertahan", 'n'),
               ("Lanjut pantau log & laporkan insiden", 'n')],
        res="Rate limiting & blokir IP")],
    yt="Soal CPNS Pranata Komputer 2026-2027: Server Diserang, Apa Langkah Pertama? #Shorts",
    cap="", tags="#soalcpns #pranatakomputer #cpns2026 #formasicpns #fungsionalid",
)
