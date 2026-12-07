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

# 7 Des 2026 - YouTube: Pengaman Pemasyarakatan Pemula
F['pengaman_pas_yt_20261207'] = dict(
    platform='yt', formasi="Pengaman Pemasyarakatan Pemula", singkat="Pengaman Pemasyarakatan",
    info=dict(pendidikan="SLTA/SMA sederajat (jenjang Pemula, golongan II/a)",
              instansi="Lapas, Rutan & LPKA - Kementerian Imigrasi dan Pemasyarakatan",
              tugas=["Penjagaan pos & pintu utama", "Kontrol keliling & penggeledahan",
                     "Pemeriksaan pengunjung & barang bawaan", "Pengawalan warga binaan & tahanan"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Pengaman Pemasyarakatan Pemula. "
           "Formasi ini terbuka untuk lulusan S M A sederajat, dan ditempatkan di Lapas, Rutan, dan L P K A di bawah Kementerian Imigrasi dan Pemasyarakatan. "
           "Tugasnya menjaga keamanan dan ketertiban: penjagaan pos, kontrol keliling, penggeledahan, pemeriksaan pengunjung, sampai pengawalan warga binaan. "
           "Ada sepuluh soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Pengaman Pemasyarakatan, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Pemeriksaan Kunjungan",
      q="Saat memeriksa barang bawaan pengunjung, Anda menemukan bungkusan kecil mencurigakan yang diselipkan di dalam nasi kotak "
        "untuk seorang warga binaan. Pengunjung mengaku tidak tahu isinya. Tindakan Anda ...",
      opts=["Mengembalikan nasi kotak dan melarang pengunjung masuk", "Mengamankan barang, membuat berita acara, dan lapor atasan",
            "Membuang isinya agar tidak sampai ke warga binaan", "Menegur pengunjung lalu kunjungan tetap berlanjut",
            "Langsung menyerahkan pengunjung ke polisi tanpa lapor atasan"],
      ans=1, scores=[2, 5, 1, 3, 4], trik="Amankan, catat, laporkan",
      steps=[("Barang mencurigakan = calon barang bukti", 'k'), ("Membuang isi » barang bukti hilang", 'r'),
             ("Membiarkan kunjungan lanjut » celah penyelundupan", 'r'), ("Bertindak sendiri tanpa lapor » salah prosedur", 'n'),
             ("Amankan + berita acara + lapor atasan", 'n')], res="Amankan & laporkan"),
 dict(cat="Kontrol Keliling",
      q="Saat kontrol keliling malam seorang diri, Anda melihat dua warga binaan berkelahi di dalam kamar hunian yang terkunci. "
        "Penghuni lain mulai ikut bersorak. Tindakan paling tepat ...",
      opts=["Membuka pintu kamar dan melerai sendirian", "Membiarkan karena nanti akan berhenti sendiri",
            "Lapor via HT ke regu jaga, minta bantuan, pantau dari luar", "Berteriak menyuruh penghuni lain melerai",
            "Mencatat kejadian dan melaporkannya besok pagi"],
      ans=2, scores=[2, 1, 5, 3, 2], trik="Jangan buka kamar sendirian",
      steps=[("Kunci: petugas sendirian, situasi memanas", 'k'), ("Buka pintu sendirian » petugas bisa disandera", 'r'),
             ("Menunda laporan » kejadian bisa meluas", 'r'), ("Lapor via HT » regu jaga datang bersama", 'n'),
             ("Pantau terus sampai bantuan tiba", 'n')], res="Lapor HT & minta bantuan"),
 dict(cat="Integritas Petugas",
      q="Saat razia kamar, Anda menemukan telepon genggam milik seorang warga binaan. Ia diam-diam menawarkan uang Rp2 juta "
        "agar temuan itu tidak dilaporkan. Sikap Anda ...",
      opts=["Menolak tegas, menyita HP, dan melaporkan upaya suap", "Menolak, tetapi mengembalikan HP agar suasana tetap kondusif",
            "Menerima uang lalu mengembalikan HP-nya", "Menyita HP tanpa melaporkan tawaran uangnya",
            "Meminta pendapat rekan razia lebih dulu"],
      ans=0, scores=[5, 2, 1, 4, 3], trik="Tolak + sita + laporkan semuanya",
      steps=[("HP di dalam Lapas/Rutan = barang terlarang", 'k'), ("Menerima uang » gratifikasi/suap", 'r'),
             ("Mengembalikan HP » pelanggaran tetap terjadi", 'r'), ("Upaya suap juga wajib dilaporkan", 'n'),
             ("Tolak tegas, sita HP, laporkan keduanya", 'n')], res="Tolak, sita & laporkan"),
 dict(cat="Penggunaan Kekuatan",
      q="Seorang warga binaan menolak masuk kamar hunian setelah jam kunjungan. Ia berteriak-teriak, tetapi tidak membawa benda "
        "berbahaya dan tidak menyerang petugas. Langkah pertama yang tepat ...",
      opts=["Langsung memborgol dan menyeretnya ke kamar", "Mengajak bicara dengan tenang dan memberi perintah jelas",
            "Membiarkannya di luar kamar sampai lelah", "Memanggil seluruh regu untuk mengepungnya",
            "Mengancam akan mencabut hak kunjungannya"],
      ans=1, scores=[2, 5, 1, 3, 2], trik="Mulai dari tindakan paling ringan",
      steps=[("Tidak bersenjata & tidak menyerang » ancaman rendah", 'k'), ("Kekuatan harus proporsional & bertahap", 'n'),
             ("Borgol/seret di awal » berlebihan, langgar HAM", 'r'), ("Membiarkan » ketertiban terganggu", 'r'),
             ("Komunikasi persuasif + perintah jelas dulu", 'n')], res="Persuasif dulu"),
 dict(cat="Pengawalan",
      q="Anda mengawal seorang warga binaan berobat ke rumah sakit di luar Lapas. Dalam perjalanan pulang, ia memohon mampir "
        "sebentar ke rumah ibunya yang sedang sakit karena kebetulan searah. Sikap Anda ...",
      opts=["Mengizinkan 10 menit karena alasan kemanusiaan", "Mengizinkan asal rekan pengawal ikut masuk rumah",
            "Menghubungi keluarganya agar datang ke rumah sakit", "Menolak dengan keras dan memarahinya",
            "Menolak dengan sopan, tetap di rute sesuai surat perintah"],
      ans=4, scores=[1, 2, 4, 3, 5], trik="Pengawalan = patuh surat perintah",
      steps=[("Rute & tujuan dibatasi surat perintah pengawalan", 'k'), ("Mampir tanpa izin » risiko kabur", 'r'),
             ("Empati tidak boleh melanggar prosedur", 'n'), ("Menolak tetap dengan sikap sopan", 'n'),
             ("Bila perlu, sarankan ajukan izin resmi", 'n')], res="Tolak sopan, ikuti rute"),
 dict(cat="UU Pemasyarakatan",
      q="Menurut UU Nomor 22 Tahun 2022 tentang Pemasyarakatan, tempat untuk melaksanakan pembinaan bagi Anak yang sedang "
        "menjalani masa pidananya disebut ...",
      n_soal="Menurut Undang-Undang nomor dua puluh dua tahun dua ribu dua puluh dua tentang Pemasyarakatan, tempat untuk melaksanakan "
             "pembinaan bagi anak yang sedang menjalani masa pidananya disebut apa?",
      opts=["Lembaga Pemasyarakatan (Lapas)", "Rumah Tahanan Negara (Rutan)", "Lembaga Pembinaan Khusus Anak (LPKA)",
            "Lembaga Penempatan Anak Sementara (LPAS)", "Balai Pemasyarakatan (Bapas)"],
      ans=2, trik="Kata kunci: anak + menjalani pidana",
      steps=[("Kata kunci: ANAK yang MENJALANI pidana", 'k'), ("Lapas » narapidana dewasa", 'n'),
             ("Rutan & LPAS » masih proses peradilan", 'r'), ("Bapas » pembimbingan kemasyarakatan", 'n'),
             ("Anak menjalani pidana » LPKA", 'n')], res="LPKA"),
 dict(cat="Fungsi Pemasyarakatan",
      q="Dalam UU Pemasyarakatan, kegiatan mencegah dan menindak gangguan keamanan dan ketertiban di Lapas atau Rutan "
        "termasuk fungsi pemasyarakatan yang disebut ...",
      opts=["Pelayanan", "Pembinaan", "Perawatan", "Pengamanan", "Pembimbingan Kemasyarakatan"],
      ans=3, trik="Kamtib = tugas inti Pengaman",
      steps=[("Kata kunci: cegah & tindak gangguan kamtib", 'k'), ("Pelayanan » untuk tahanan & anak", 'n'),
             ("Pembinaan » kepribadian & kemandirian", 'n'), ("Perawatan » kesehatan & kebutuhan dasar", 'n'),
             ("Cegah + tindak gangguan kamtib = Pengamanan", 'n')], res="Pengamanan"),
 dict(cat="Hitungan Kapasitas",
      q="Sebuah Lapas berkapasitas 600 orang saat ini dihuni 1.050 warga binaan. Berapa persen kelebihan hunian (overkapasitas) "
        "Lapas tersebut?",
      n_soal="Sebuah Lapas berkapasitas enam ratus orang saat ini dihuni seribu lima puluh warga binaan. "
             "Berapa persen kelebihan hunian, atau overkapasitas, Lapas tersebut?",
      opts=["43%", "57%", "75%", "175%", "45%"],
      ans=2, trik="Kelebihan dibagi KAPASITAS",
      steps=[("Kelebihan = 1.050 - 600 = 450 orang", 'n'), ("Bagi dengan kapasitas: 450 : 600", 'k'),
             ("450 : 600 = 0,75 = 75%", 'n'), ("Jebakan: 1.050 : 600 = 175% (itu tingkat hunian)", 'r'),
             ("Jebakan: 450 : 1.050 = 43% (pembagi salah)", 'r')], res="75%"),
 dict(cat="Jadwal Regu Jaga",
      q="Empat regu jaga bertugas bergiliran masing-masing 8 jam: Regu 1 mulai pukul 07.00 hari pertama, lalu Regu 2, Regu 3, "
        "Regu 4, kembali ke Regu 1, dan seterusnya tanpa henti. Regu yang bertugas pada hari ketiga pukul 16.00 adalah ...",
      n_soal="Empat regu jaga bertugas bergiliran masing-masing delapan jam. Regu satu mulai pukul tujuh pagi hari pertama, lalu regu dua, "
             "regu tiga, regu empat, kembali ke regu satu, dan seterusnya tanpa henti. Regu yang bertugas pada hari ketiga pukul empat sore adalah?",
      opts=["Regu 1", "Regu 2", "Regu 3", "Regu 4", "Tidak dapat ditentukan"],
      ans=3, trik="Sehari 3 sif, cari sisa bagi 4",
      steps=[("Sehari 24 jam = 3 sif (07-15, 15-23, 23-07)", 'n'), ("Hari ke-3 pukul 16.00 = sif ke-2 hari itu", 'n'),
             ("Urutan sif ke-: 3 + 3 + 2 = 8", 'k'), ("8 : 4 = 2 sisa 0 » regu terakhir", 'n'),
             ("Sif ke-8 = Regu 4", 'n')], res="Regu 4"),
 dict(cat="Serah Terima Jaga",
      q="Saat apel serah terima jaga, buku laporan mencatat 312 warga binaan, tetapi hasil hitung fisik hanya 311 orang. "
        "Regu yang akan pulang mendesak agar serah terima segera ditandatangani. Sikap Anda ...",
      opts=["Menandatangani dulu, selisih dicek besok", "Menghitung ulang bersama dan cek data izin keluar, belum tanda tangan",
            "Menolak menerima jaga dan pulang", "Mengubah angka di buku menjadi 311",
            "Langsung membunyikan alarm pelarian"],
      ans=1, scores=[1, 5, 2, 1, 3], trik="Selisih 1 orang = belum boleh serah terima",
      steps=[("Jumlah penghuni wajib cocok saat serah terima", 'k'), ("Tanda tangan dulu » tanggung jawab berpindah", 'r'),
             ("Ubah angka » manipulasi laporan", 'r'), ("Cek izin berobat, sidang, atau pemindahan", 'n'),
             ("Tetap selisih » lapor atasan & siaga", 'n')], res="Hitung ulang & cek data"),
    ])
