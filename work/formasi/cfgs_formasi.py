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

# 7 Des 2026 - YouTube: Pembina Keamanan Pemasyarakatan Ahli Pertama
F['pembina_kamtib_yt_20261207'] = dict(
    platform='yt', formasi="Pembina Keamanan Pemasyarakatan Ahli Pertama", singkat="Pembina Keamanan Pas",
    info=dict(pendidikan="S1/D4 (jenjang Ahli Pertama, golongan III/a), prodi sesuai pengumuman",
              instansi="Lapas, Rutan, LPKA & Kanwil - Kementerian Imigrasi dan Pemasyarakatan",
              tugas=["Pencegahan: deteksi dini & pemetaan risiko kamtib", "Penindakan gangguan keamanan & ketertiban",
                     "Pemulihan situasi pasca gangguan kamtib", "Menyusun rencana pengamanan & kontinjensi"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Pembina Keamanan Pemasyarakatan Ahli Pertama. "
           "Formasi ini untuk lulusan S1 atau D4 sesuai kualifikasi di pengumuman resmi, dan ditempatkan di Lapas, Rutan, L P K A, serta kantor wilayah "
           "Kementerian Imigrasi dan Pemasyarakatan. Tugasnya melakukan pembinaan keamanan dan ketertiban: pencegahan lewat deteksi dini dan pemetaan risiko, "
           "penindakan gangguan, sampai pemulihan situasi. Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Pembina Keamanan Pemasyarakatan, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Lingkup Tugas Kamtib",
      q="Setelah kerusuhan di blok hunian berhasil dikendalikan, petugas memperbaiki pintu yang rusak, menata ulang penempatan "
        "warga binaan, dan mengembalikan jadwal kegiatan seperti semula. Rangkaian kegiatan ini termasuk tahap ...",
      opts=["Pencegahan", "Penindakan", "Pemulihan", "Pengamatan", "Pembinaan kepribadian"],
      ans=2, trik="Setelah terkendali = pemulihan",
      steps=[("Tugas kamtib: pencegahan, penindakan, pemulihan", 'k'), ("Pencegahan » sebelum gangguan terjadi", 'n'),
             ("Penindakan » saat gangguan berlangsung", 'r'), ("Kata kunci: SETELAH berhasil dikendalikan", 'k'),
             ("Kembalikan kondisi normal = Pemulihan", 'n')], res="Pemulihan"),
 dict(cat="Deteksi Dini",
      q="Seorang warga binaan diam-diam memberi informasi bahwa beberapa penghuni blok C merencanakan pelarian minggu depan. "
        "Informasi itu belum didukung bukti lain. Langkah Anda yang paling tepat ...",
      opts=["Mengabaikan karena belum ada bukti", "Langsung memindahkan seluruh penghuni blok C",
            "Mengumumkan rencana itu agar penghuni takut", "Verifikasi info, tingkatkan pengawasan tertutup, lapor pimpinan",
            "Menginterogasi keras semua penghuni blok C"],
      ans=3, scores=[1, 3, 1, 5, 2], trik="Info intelijen: verifikasi dulu, jangan bocor",
      steps=[("Info dari satu sumber = belum terverifikasi", 'k'), ("Mengabaikan » kehilangan peringatan dini", 'r'),
             ("Diumumkan » pelaku tahu, rencana berubah", 'r'), ("Pindah massal/interogasi » berlebihan", 'n'),
             ("Verifikasi + awasi tertutup + lapor pimpinan", 'n')], res="Verifikasi & awasi tertutup"),
 dict(cat="Rasio Pengamanan",
      q="Sebuah Rutan dihuni 1.200 tahanan. Terdapat 60 petugas pengamanan yang dibagi rata ke dalam 4 regu jaga, dan setiap saat "
        "hanya satu regu yang bertugas. Rasio petugas terhadap penghuni pada saat bertugas adalah ...",
      n_soal="Sebuah Rutan dihuni seribu dua ratus tahanan. Terdapat enam puluh petugas pengamanan yang dibagi rata ke dalam empat regu jaga, "
             "dan setiap saat hanya satu regu yang bertugas. Rasio petugas terhadap penghuni pada saat bertugas adalah?",
      opts=["1 : 20", "1 : 40", "1 : 60", "1 : 80", "1 : 300"],
      ans=3, trik="Hitung petugas yang BERTUGAS saja",
      steps=[("Kunci: hanya 1 regu yang bertugas", 'k'), ("Petugas per regu = 60 : 4 = 15 orang", 'n'),
             ("Rasio = 1.200 : 15 = 80", 'n'), ("Jebakan: 1.200 : 60 = 20 (semua regu)", 'r'),
             ("Jawaban: 1 petugas : 80 penghuni", 'n')], res="1 : 80"),
 dict(cat="Pemetaan Risiko",
      q="Skor risiko = kemungkinan x dampak (skala 1-5). Pelarian: 2 x 5. Peredaran HP: 5 x 3. Perkelahian: 4 x 3. "
        "Kebakaran: 1 x 5. Penyelundupan narkoba: 3 x 4. Gangguan yang harus diprioritaskan pertama adalah ...",
      n_soal="Skor risiko sama dengan kemungkinan dikali dampak, skala satu sampai lima. Pelarian: dua kali lima. Peredaran H P: lima kali tiga. "
             "Perkelahian: empat kali tiga. Kebakaran: satu kali lima. Penyelundupan narkoba: tiga kali empat. Gangguan yang harus diprioritaskan pertama adalah?",
      opts=["Pelarian", "Peredaran HP", "Perkelahian", "Kebakaran", "Penyelundupan narkoba"],
      ans=1, trik="Kalikan dulu, baru bandingkan",
      steps=[("Pelarian 10, Kebakaran 5", 'n'), ("Perkelahian 12, Narkoba 12", 'n'),
             ("Peredaran HP = 5 x 3 = 15 (tertinggi)", 'k'), ("Jebakan: pilih dampak terbesar (pelarian)", 'r'),
             ("Prioritas = skor terbesar » Peredaran HP", 'n')], res="Peredaran HP"),
 dict(cat="Penilaian Risiko",
      q="Hasil asesmen menunjukkan seorang narapidana berisiko tinggi: pernah mencoba melarikan diri, aktif menghasut penghuni lain, "
        "dan menolak mengikuti program pembinaan. Rekomendasi penempatan yang paling tepat ...",
      opts=["Blok umum agar cepat berbaur", "Kamar bersama narapidana yang kooperatif",
            "Lapas terbuka agar termotivasi", "Dibiarkan di tempat lama sambil menunggu",
            "Lapas dengan tingkat pengamanan tinggi sesuai hasil asesmen"],
      ans=4, trik="Tingkat risiko = tingkat pengamanan",
      steps=[("Penempatan mengikuti hasil asesmen risiko", 'k'), ("Risiko tinggi: kabur + menghasut + menolak", 'n'),
             ("Blok umum/kamar bersama » hasutan menyebar", 'r'), ("Lapas terbuka » untuk risiko rendah", 'r'),
             ("Risiko tinggi » pengamanan tinggi", 'n')], res="Pengamanan tinggi"),
 dict(cat="Evaluasi Razia",
      q="Dalam tiga bulan, razia kamar selalu nihil temuan, padahal sinyal telepon dari dalam blok terus terdeteksi. "
        "Razia selama ini digelar setiap Jumat pagi oleh regu yang sama. Analisis dan langkah paling tepat ...",
      opts=["Razia sudah efektif, tidak perlu diubah", "Menambah frekuensi razia tetap setiap Jumat",
            "Pola razia bocor: buat jadwal acak, tim gabungan, dan rahasia", "Memasang pengumuman larangan HP lebih banyak",
            "Menghentikan razia karena tidak ada hasil"],
      ans=2, scores=[1, 2, 5, 3, 1], trik="Nihil terus + pola tetap = bocor",
      steps=[("Fakta: sinyal ada, temuan nihil", 'k'), ("Jadwal & regu tetap » mudah ditebak", 'n'),
             ("Kesimpulan: informasi razia diduga bocor", 'k'), ("Tetap Jumat/berhenti razia » masalah tetap", 'r'),
             ("Acak waktu, tim gabungan, rahasiakan", 'n')], res="Razia acak & rahasia"),
 dict(cat="Hitungan Evaluasi",
      q="Setelah program razia terpadu, temuan barang terlarang turun dari 80 kasus pada triwulan I menjadi 60 kasus pada triwulan II. "
        "Persentase penurunan temuan tersebut adalah ...",
      n_soal="Setelah program razia terpadu, temuan barang terlarang turun dari delapan puluh kasus pada triwulan satu menjadi enam puluh kasus "
             "pada triwulan dua. Persentase penurunan temuan tersebut adalah?",
      opts=["20%", "25%", "33,3%", "40%", "75%"],
      ans=1, trik="Selisih dibagi nilai AWAL",
      steps=[("Selisih = 80 - 60 = 20 kasus", 'n'), ("Bagi dengan nilai awal: 20 : 80", 'k'),
             ("20 : 80 = 0,25 = 25%", 'n'), ("Jebakan: 20 : 60 = 33,3% (pembagi akhir)", 'r'),
             ("Jebakan: 60 : 80 = 75% (itu sisa)", 'r')], res="25%"),
 dict(cat="Pemulihan Pasca Gangguan",
      q="Kericuhan di aula kunjungan baru saja berhasil diredam. Beberapa warga binaan sempat berlarian ke berbagai arah. "
        "Langkah pertama yang paling tepat setelah situasi terkendali ...",
      opts=["Langsung membuka kembali layanan kunjungan", "Menghitung dan mencocokkan jumlah penghuni serta cek korban",
            "Mencari dan menghukum provokator saat itu juga", "Membuat rilis berita untuk media",
            "Memulangkan seluruh petugas yang kelelahan"],
      ans=1, scores=[1, 5, 3, 2, 1], trik="Pertama: pastikan semua penghuni ada",
      steps=[("Penghuni sempat berlarian » risiko kabur", 'k'), ("Prioritas: jumlah penghuni cocok + korban", 'n'),
             ("Buka layanan lagi » situasi belum pulih", 'r'), ("Hukum provokator » perlu pemeriksaan dulu", 'r'),
             ("Hitung, cek korban, amankan lokasi", 'n')], res="Hitung penghuni & cek korban"),
 dict(cat="UU Pemasyarakatan",
      q="Menurut UU Nomor 22 Tahun 2022 tentang Pemasyarakatan, berikut ini yang BUKAN termasuk fungsi pemasyarakatan adalah ...",
      n_soal="Menurut Undang-Undang nomor dua puluh dua tahun dua ribu dua puluh dua tentang Pemasyarakatan, "
             "berikut ini yang bukan termasuk fungsi pemasyarakatan adalah?",
      opts=["Pelayanan", "Pengamatan", "Pengamanan", "Pembimbingan Kemasyarakatan", "Penyidikan"],
      ans=4, trik="Penyidikan = ranah penegak hukum lain",
      steps=[("Fungsi: pelayanan, pembinaan, pembimbingan", 'n'), ("+ perawatan, pengamanan, pengamatan", 'n'),
             ("Jebakan: pengamatan mirip, tapi termasuk", 'r'), ("Penyidikan » tahap sistem peradilan pidana", 'k'),
             ("Bukan fungsi pemasyarakatan: Penyidikan", 'n')], res="Penyidikan"),
 dict(cat="Analisis Kerawanan",
      q="Data enam bulan terakhir: sebagian besar insiden penyelundupan terjadi pada pukul 06.45-07.15 dan 18.45-19.15, "
        "yaitu saat pergantian regu jaga. Rekomendasi pengamanan yang paling tepat ...",
      n_soal="Data enam bulan terakhir: sebagian besar insiden penyelundupan terjadi sekitar pukul tujuh pagi dan pukul tujuh malam, "
             "yaitu saat pergantian regu jaga. Rekomendasi pengamanan yang paling tepat apa?",
      opts=["Menambah CCTV di seluruh blok", "Serah terima tumpang tindih di pos, ada yang tetap mengawasi",
            "Menghapus pergantian regu jaga", "Menambah hukuman bagi penyelundup",
            "Mempercepat apel serah terima jadi 5 menit"],
      ans=1, scores=[3, 5, 1, 2, 2], trik="Atasi celah di jam rawan",
      steps=[("Pola: insiden di jam pergantian jaga", 'k'), ("Penyebab: pengawasan kosong saat serah terima", 'n'),
             ("Tambah CCTV/hukuman » tidak menutup celah", 'r'), ("Hapus pergantian/apel kilat » tidak realistis", 'r'),
             ("Overlap: regu lama awasi sampai regu baru siap", 'n')], res="Serah terima overlap"),
 dict(cat="Rencana Kontinjensi",
      q="Saat menyusun rencana kontinjensi kebakaran di Lapas, titik kumpul evakuasi warga binaan paling tepat ditetapkan di ...",
      opts=["Area terbuka di dalam lingkungan Lapas yang terkendali", "Luar tembok Lapas agar paling aman dari api",
            "Kamar hunian masing-masing", "Rumah warga terdekat", "Lokasi bebas, sesuai pilihan warga binaan"],
      ans=0, scores=[5, 2, 1, 1, 1], trik="Aman dari api + tetap dalam pengamanan",
      steps=[("Dua syarat: selamat dari api & tetap terkendali", 'k'), ("Luar tembok » risiko pelarian massal", 'r'),
             ("Kamar hunian » terjebak api", 'r'), ("Rumah warga/bebas » kehilangan kendali", 'n'),
             ("Area terbuka dalam Lapas yang terkendali", 'n')], res="Area terbuka dalam Lapas"),
    ])

# 7 Des 2026 - YouTube: Analis Perkara Peradilan (Calon Hakim) Peradilan Agama
F['app_hakim_pa_yt_20261207'] = dict(
    platform='yt', formasi="Analis Perkara Peradilan (Calon Hakim) Peradilan Agama", singkat="APP Calon Hakim PA",
    info=dict(pendidikan="S-1 Syariah/Hukum Islam (Hukum Keluarga Islam, Muamalah, dll.) sesuai pengumuman",
              instansi="Pengadilan Agama & Mahkamah Syar'iyah - Mahkamah Agung RI",
              tugas=["Menganalisis & menelaah berkas perkara", "Mendukung administrasi & manajemen perkara",
                     "Perkara keluarga, waris & ekonomi syariah", "Mengikuti pendidikan calon hakim"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Analis Perkara Peradilan, calon hakim Peradilan Agama, di Mahkamah Agung. "
           "Formasi ini untuk lulusan S1 syariah atau hukum Islam sesuai kualifikasi di pengumuman resmi, dan ditempatkan di Pengadilan Agama dan Mahkamah Syar'iyah. "
           "Tugasnya menganalisis dan menelaah berkas perkara, mendukung manajemen perkara, lalu mengikuti pendidikan calon hakim untuk diangkat menjadi hakim. "
           "Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Analis Perkara Peradilan calon hakim, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Kompetensi Absolut",
      q="Rahmat, nasabah muslim, digugat Bank Syariah Amanah karena wanprestasi akad murabahah pembiayaan rumah. "
        "Akadnya tidak memuat klausul arbitrase. Pengadilan yang berwenang memeriksa perkara ini adalah ...",
      opts=["Pengadilan Negeri", "Pengadilan Agama", "Badan Arbitrase Syariah Nasional (wajib)",
            "Pengadilan Tata Usaha Negara", "Otoritas Jasa Keuangan"],
      ans=1, trik="Akad syariah = Pengadilan Agama",
      steps=[("Kata kunci: akad murabahah = ekonomi syariah", 'k'), ("UU 3/2006: ekonomi syariah wewenang PA", 'n'),
             ("Putusan MK 93/PUU-X/2012 menegaskan PA", 'n'), ("Basyarnas hanya jika ada klausul arbitrase", 'r'),
             ("Jebakan: sengketa bank » Pengadilan Negeri", 'r')], res="Pengadilan Agama"),
 dict(cat="Kompetensi Relatif",
      q="Siti tinggal di Semarang, suaminya Andi tinggal di Surabaya, dan mereka dulu menikah di Solo. "
        "Siti hendak mengajukan cerai gugat. Gugatan diajukan ke ...",
      opts=["PA Surabaya", "PA Solo", "PA Semarang", "PA mana saja yang dipilih Siti", "Pengadilan Tinggi Agama Jawa Tengah"],
      ans=2, trik="Cerai gugat = PA tempat tinggal ISTRI",
      steps=[("Cerai gugat = istri sebagai penggugat", 'k'), ("Pasal 73 UU 7/1989: PA kediaman penggugat", 'n'),
             ("Jebakan: asas umum » domisili tergugat (Surabaya)", 'r'), ("Tempat menikah tidak menentukan", 'r'),
             ("Istri di Semarang » PA Semarang", 'n')], res="PA Semarang"),
 dict(cat="Kompetensi Relatif",
      q="Budi tinggal di Bandung dan hendak mengajukan cerai talak terhadap istrinya, Rina, yang tinggal di Bogor. "
        "Rina tidak pernah meninggalkan kediaman bersama tanpa izin. Permohonan diajukan ke ...",
      opts=["PA Bogor", "PA Bandung", "PA tempat akad nikah", "PA Jakarta Pusat", "Bebas, sesuai kesepakatan"],
      ans=0, trik="Talak maupun gugat: ikut kediaman istri",
      steps=[("Cerai talak = suami sebagai pemohon", 'k'), ("Pasal 66 UU 7/1989: PA kediaman termohon", 'n'),
             ("Termohon = istri (Rina) di Bogor", 'n'), ("Kecuali istri pergi tanpa izin » PA suami", 'r'),
             ("Jebakan: pemohon di Bandung » PA Bandung", 'r')], res="PA Bogor"),
 dict(cat="Mediasi Perma 1/2016",
      q="Menurut Perma Nomor 1 Tahun 2016, perkara berikut yang WAJIB lebih dulu menempuh mediasi adalah ...",
      n_soal="Menurut Peraturan Mahkamah Agung nomor satu tahun dua ribu enam belas, perkara berikut yang wajib lebih dulu menempuh mediasi adalah?",
      opts=["Perkara yang tergugatnya tidak hadir meski dipanggil patut", "Permohonan pembatalan perkawinan",
            "Gugatan rekonvensi (gugatan balik)", "Cerai gugat yang kedua pihaknya hadir", "Gugatan sederhana"],
      ans=3, trik="Kedua pihak hadir = wajib mediasi",
      steps=[("Asas: sengketa perdata wajib mediasi", 'k'), ("Pengecualian: pihak tak hadir (verstek)", 'r'),
             ("Pengecualian: pembatalan/pengesahan perkawinan", 'r'), ("Pengecualian: rekonvensi & gugatan sederhana", 'r'),
             ("Cerai gugat, para pihak hadir » wajib", 'n')], res="Cerai gugat, pihak hadir"),
 dict(cat="Hitungan Waris",
      q="Pak Hasan wafat meninggalkan seorang istri, seorang anak laki-laki, dan seorang anak perempuan. Harta warisan "
        "setelah dikurangi utang dan wasiat Rp240 juta. Menurut KHI, bagian anak perempuan adalah ...",
      n_soal="Pak Hasan wafat meninggalkan seorang istri, seorang anak laki-laki, dan seorang anak perempuan. Harta warisan "
             "setelah dikurangi utang dan wasiat dua ratus empat puluh juta rupiah. Menurut K H I, bagian anak perempuan adalah?",
      opts=["Rp80 juta", "Rp60 juta", "Rp105 juta", "Rp120 juta", "Rp70 juta"],
      ans=4, trik="Istri dulu, sisanya 2 : 1",
      steps=[("Ada anak » istri 1/8 = Rp30 juta", 'n'), ("Sisa (ashabah) = 240 - 30 = Rp210 juta", 'k'),
             ("Laki : perempuan = 2 : 1 » 3 bagian", 'n'), ("Perempuan = 1/3 x 210 = Rp70 juta", 'n'),
             ("Jebakan: 240 : 3 = Rp80 juta (istri lupa)", 'r')], res="Rp70 juta"),
 dict(cat="Hitungan Waris",
      q="Ahmad wafat tanpa anak, meninggalkan istri, ayah, dan ibu. Harta warisan bersih Rp120 juta. "
        "Menurut Pasal 178 KHI, bagian ibu adalah ...",
      n_soal="Ahmad wafat tanpa anak, meninggalkan istri, ayah, dan ibu. Harta warisan bersih seratus dua puluh juta rupiah. "
             "Menurut pasal seratus tujuh puluh delapan K H I, bagian ibu adalah?",
      opts=["Rp40 juta", "Rp20 juta", "Rp30 juta", "Rp60 juta", "Rp45 juta"],
      ans=2, trik="Ibu + ayah + pasangan = 1/3 SISA",
      steps=[("Tanpa anak » istri 1/4 = Rp30 juta", 'n'), ("Sisa = 120 - 30 = Rp90 juta", 'n'),
             ("Bersama ayah & janda: ibu 1/3 dari SISA", 'k'), ("Ibu = 1/3 x 90 = Rp30 juta", 'n'),
             ("Jebakan: 1/3 x 120 = Rp40 juta", 'r')], res="Rp30 juta"),
 dict(cat="Masa Iddah",
      q="Seorang istri ditinggal mati suaminya dan tidak dalam keadaan hamil. Menurut Kompilasi Hukum Islam, "
        "masa iddahnya adalah ...",
      opts=["90 hari", "100 hari", "120 hari", "130 hari", "3 kali suci"],
      ans=3, trik="Cerai mati = 130, cerai hidup = min 90",
      steps=[("Kata kunci: cerai MATI, tidak hamil", 'k'), ("Pasal 153 KHI: cerai mati = 130 hari", 'n'),
             ("Jebakan: 90 hari » cerai hidup, masih haid", 'r'), ("Jebakan: 3 kali suci » juga cerai hidup", 'r'),
             ("Jika hamil » sampai melahirkan", 'n')], res="130 hari"),
 dict(cat="Upaya Hukum",
      q="Tergugat tidak pernah hadir meski dipanggil patut, sehingga gugatan dikabulkan dengan verstek. "
        "Setelah putusan diberitahukan, upaya hukum yang tepat bagi tergugat adalah ...",
      opts=["Banding", "Kasasi", "Perlawanan (verzet)", "Peninjauan kembali", "Perlawanan pihak ketiga (derden verzet)"],
      ans=2, trik="Verstek dilawan dengan verzet",
      steps=[("Kata kunci: putusan VERSTEK", 'k'), ("Upaya hukum terhadap verstek = verzet", 'n'),
             ("Diajukan 14 hari setelah pemberitahuan", 'n'), ("Banding/kasasi bukan langkah pertamanya", 'r'),
             ("Jebakan: derden verzet » pihak ketiga", 'r')], res="Verzet"),
 dict(cat="Tenggang Waktu Banding",
      q="Putusan cerai gugat diucapkan pada 5 Maret dan dihadiri kedua pihak. Batas akhir pengajuan permohonan banding "
        "(14 hari) jatuh pada tanggal ...",
      n_soal="Putusan cerai gugat diucapkan pada tanggal lima Maret dan dihadiri kedua pihak. Batas akhir pengajuan permohonan banding, "
             "empat belas hari, jatuh pada tanggal berapa?",
      opts=["19 Maret", "18 Maret", "20 Maret", "26 Maret", "5 April"],
      ans=0, trik="Hari pertama = esok hari setelah putusan",
      steps=[("Para pihak hadir » dihitung sejak diucapkan", 'k'), ("Hari ke-1 = 6 Maret", 'n'),
             ("Hari ke-14 = 6 + 13 = 19 Maret", 'n'), ("Jebakan: 5 + 14 dihitung dari 5 Maret", 'r'),
             ("Jebakan: 5 April » itu tenggang 30 hari", 'r')], res="19 Maret"),
 dict(cat="Integritas Aparatur",
      q="Seorang pihak berperkara datang membawa bingkisan untuk Anda dan meminta agar berkas perkaranya didahulukan "
        "untuk segera disidangkan. Sikap Anda ...",
      opts=["Menerima bingkisan tetapi tetap memproses sesuai urutan", "Menolak keras lalu mengusirnya",
            "Menerima dan mendahulukan berkasnya", "Menyarankan ia memberikan bingkisan ke panitera",
            "Menolak dengan sopan, menjelaskan prosedur, dan melapor ke atasan"],
      ans=4, scores=[2, 3, 1, 1, 5], trik="Tolak sopan, jelaskan, laporkan",
      steps=[("Hadiah terkait perkara = gratifikasi", 'k'), ("Menerima » melanggar integritas peradilan", 'r'),
             ("Mendahulukan » perlakuan tidak adil", 'r'), ("Menolak tetap dengan pelayanan yang sopan", 'n'),
             ("Laporkan upaya itu ke atasan/SIWAS", 'n')], res="Tolak & laporkan"),
 dict(cat="Analisis Kinerja Perkara",
      q="Pada awal tahun, sebuah Pengadilan Agama memiliki sisa 120 perkara. Selama setahun masuk 480 perkara dan "
        "berhasil diputus 540 perkara. Rasio penyelesaian perkaranya adalah ...",
      n_soal="Pada awal tahun, sebuah Pengadilan Agama memiliki sisa seratus dua puluh perkara. Selama setahun masuk empat ratus delapan puluh perkara, "
             "dan berhasil diputus lima ratus empat puluh perkara. Rasio penyelesaian perkaranya adalah?",
      opts=["80%", "90%", "112,5%", "88,9%", "10%"],
      ans=1, trik="Beban = sisa awal + masuk",
      steps=[("Beban perkara = 120 + 480 = 600", 'k'), ("Rasio = diputus : beban = 540 : 600", 'n'),
             ("540 : 600 = 0,9 = 90%", 'n'), ("Jebakan: 540 : 480 = 112,5% (lupa sisa)", 'r'),
             ("Sisa akhir tahun = 600 - 540 = 60", 'n')], res="90%"),
    ])

# 7 Des 2026 - YouTube: Pengadministrasi Perkantoran
F['pengadm_perkantoran_yt_20261207'] = dict(
    platform='yt', formasi="Pengadministrasi Perkantoran", singkat="Pengadministrasi Perkantoran",
    info=dict(pendidikan="SLTA/SMA/SMK sederajat (jabatan pelaksana)",
              instansi="Instansi pemerintah pusat & daerah (PNS dan PPPK)",
              tugas=["Mengelola surat masuk, surat keluar & disposisi", "Menata dan menyimpan arsip kantor",
                     "Mengurus perlengkapan & jadwal kegiatan kantor", "Pelayanan publik / customer service"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Pengadministrasi Perkantoran. "
           "Formasi ini terbuka untuk lulusan S M A atau S M K sederajat, dan dibutuhkan hampir di semua instansi pemerintah, pusat maupun daerah. "
           "Tugasnya mendukung administrasi perkantoran: mengelola surat dan disposisi, menata arsip, mengurus perlengkapan dan jadwal kantor, sampai melayani masyarakat. "
           "Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Pengadministrasi Perkantoran, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Alur Surat Masuk",
      q="Perhatikan kegiatan berikut: (P) mencatat di buku agenda, (Q) menerima surat, (R) mendistribusikan ke unit tujuan, "
        "(S) menyortir surat, (T) meminta disposisi pimpinan. Urutan penanganan surat masuk yang tepat adalah ...",
      n_soal="Perhatikan kegiatan berikut. P, mencatat di buku agenda. Q, menerima surat. R, mendistribusikan ke unit tujuan. "
             "S, menyortir surat. T, meminta disposisi pimpinan. Urutan penanganan surat masuk yang tepat adalah?",
      opts=["Q - P - S - T - R", "Q - S - P - T - R", "S - Q - P - R - T", "Q - S - T - P - R", "Q - P - T - S - R"],
      ans=1, trik="Terima, pilah, catat, disposisi, kirim",
      steps=[("Langkah pertama pasti menerima (Q)", 'n'), ("Disortir dulu (S) baru dicatat (P)", 'k'),
             ("Jebakan: dicatat sebelum disortir", 'r'), ("Disposisi (T) sebelum didistribusikan (R)", 'n'),
             ("Urutan: Q - S - P - T - R", 'n')], res="Q - S - P - T - R"),
 dict(cat="Surat Rahasia",
      q="Anda menerima surat beramplop tertutup bercap RAHASIA yang ditujukan langsung kepada Kepala Dinas. "
        "Pimpinan sedang dinas luar dua hari. Tindakan paling tepat ...",
      opts=["Membuka surat agar isinya bisa segera ditindaklanjuti", "Menyerahkan ke sekretaris untuk dibuka dan dibaca",
            "Mencatat data dari luar amplop, tidak dibuka, simpan aman dan kabari pimpinan", "Menyimpan di meja pimpinan tanpa dicatat",
            "Memfoto amplop lalu mengirimnya ke grup kantor"],
      ans=2, scores=[1, 2, 5, 3, 1], trik="Rahasia = tidak dibuka",
      steps=[("Surat RAHASIA hanya dibuka oleh yang dituju", 'k'), ("Membuka/menyerahkan ke orang lain » bocor", 'r'),
             ("Disebar ke grup » melanggar kerahasiaan", 'r'), ("Tetap dicatat dari data di luar amplop", 'n'),
             ("Simpan aman + informasikan ke pimpinan", 'n')], res="Catat, simpan aman, kabari"),
 dict(cat="Sistem Penyimpanan Arsip",
      q="Bagian kepegawaian ingin berkas setiap pegawai mudah ditemukan dan tidak tertukar meskipun ada pegawai bernama sama. "
        "Berkas lalu disusun berurutan berdasarkan NIP. Sistem penyimpanan arsip yang digunakan adalah ...",
      n_soal="Bagian kepegawaian ingin berkas setiap pegawai mudah ditemukan dan tidak tertukar, meskipun ada pegawai bernama sama. "
             "Berkas lalu disusun berurutan berdasarkan N I P. Sistem penyimpanan arsip yang digunakan adalah?",
      opts=["Sistem abjad", "Sistem pokok soal (subjek)", "Sistem wilayah", "Sistem nomor", "Sistem tanggal (kronologis)"],
      ans=3, trik="Kode angka unik = sistem nomor",
      steps=[("Kata kunci: disusun berdasarkan NIP (angka)", 'k'), ("Abjad » rawan tertukar bila nama sama", 'r'),
             ("Wilayah » berdasarkan daerah/lokasi", 'n'), ("Tanggal » berdasarkan waktu surat", 'n'),
             ("Kode angka unik tiap berkas = sistem nomor", 'n')], res="Sistem nomor"),
 dict(cat="Jadwal Retensi Arsip",
      q="Menurut Jadwal Retensi Arsip, sebuah berkas memiliki masa aktif 2 tahun yang dihitung mulai 1 Januari 2022, "
        "lalu masa inaktif 3 tahun, dengan keterangan musnah. Berkas itu paling cepat dapat diusulkan musnah pada tahun ...",
      n_soal="Menurut Jadwal Retensi Arsip, sebuah berkas memiliki masa aktif dua tahun yang dihitung mulai satu Januari dua ribu dua puluh dua, "
             "lalu masa inaktif tiga tahun, dengan keterangan musnah. Berkas itu paling cepat dapat diusulkan musnah pada tahun berapa?",
      opts=["2024", "2025", "2026", "2027", "2028"],
      ans=3, trik="Aktif + inaktif habis, tahun berikutnya",
      steps=[("Aktif 2 tahun: 2022 dan 2023", 'n'), ("Inaktif 3 tahun: 2024, 2025, 2026", 'n'),
             ("Total retensi 5 tahun berakhir akhir 2026", 'k'), ("Jebakan: 2022 + 3 = 2025 (lupa masa aktif)", 'r'),
             ("Diusulkan musnah mulai 2027", 'n')], res="2027"),
 dict(cat="Pelayanan Publik",
      q="Seorang warga marah-marah di meja layanan karena sudah menunggu satu jam, padahal berkasnya ternyata kurang "
        "satu dokumen. Antrean di belakangnya masih panjang. Sikap Anda ...",
      opts=["Meminta satpam membawanya keluar", "Mendengarkan dengan tenang, minta maaf atas lamanya antrean, jelaskan dokumen yang kurang",
            "Langsung memproses berkasnya walau dokumen kurang", "Menjelaskan bahwa itu kesalahannya sendiri",
            "Mendahulukan antrean lain sampai ia tenang"],
      ans=1, scores=[1, 5, 2, 2, 3], trik="Dengar, empati, beri solusi jelas",
      steps=[("Inti: warga kecewa + syarat belum lengkap", 'k'), ("Proses walau kurang » melanggar prosedur", 'r'),
             ("Menyalahkan warga » memperkeruh suasana", 'r'), ("Dengarkan & tunjukkan empati lebih dulu", 'n'),
             ("Jelaskan kekurangan + cara melengkapinya", 'n')], res="Empati + solusi jelas"),
 dict(cat="Etika Bertelepon",
      q="Seorang penelepon dari instansi mitra ingin berbicara dengan Kepala Bagian yang sedang memimpin rapat penting. "
        "Ia mengatakan urusannya mendesak. Tindakan Anda ...",
      opts=["Langsung masuk ruang rapat menyerahkan telepon", "Meminta penelepon menelepon lagi besok",
            "Memberikan nomor HP pribadi Kepala Bagian", "Mencatat nama, instansi, nomor, dan pesan, lalu sampaikan saat ada kesempatan",
            "Mengatakan Kepala Bagian sedang tidak di kantor"],
      ans=3, scores=[3, 2, 1, 5, 1], trik="Catat lengkap, sampaikan segera",
      steps=[("Rapat penting jangan dipotong tanpa izin", 'k'), ("Beri nomor pribadi » langgar privasi", 'r'),
             ("Berbohong » tidak jujur pada mitra", 'r'), ("Catat: nama, instansi, nomor, isi pesan", 'n'),
             ("Sampaikan ke pimpinan saat jeda rapat", 'n')], res="Catat pesan lengkap"),
 dict(cat="Pengelolaan Perlengkapan",
      q="Pemakaian kertas HVS rata-rata 15 rim per minggu. Pemesanan ke penyedia membutuhkan waktu 2 minggu sampai barang tiba, "
        "dan kantor menetapkan stok pengaman 10 rim. Pemesanan ulang harus dilakukan saat stok tersisa ...",
      n_soal="Pemakaian kertas H V S rata-rata lima belas rim per minggu. Pemesanan ke penyedia membutuhkan waktu dua minggu sampai barang tiba, "
             "dan kantor menetapkan stok pengaman sepuluh rim. Pemesanan ulang harus dilakukan saat stok tersisa berapa rim?",
      opts=["25 rim", "30 rim", "40 rim", "20 rim", "45 rim"],
      ans=2, trik="Pakai x waktu tunggu + stok pengaman",
      steps=[("Rumus: pemakaian x waktu tunggu + stok pengaman", 'k'), ("Pemakaian selama tunggu: 15 x 2 = 30 rim", 'n'),
             ("Tambah stok pengaman: 30 + 10 = 40 rim", 'n'), ("Jebakan: 30 rim (lupa stok pengaman)", 'r'),
             ("Jebakan: 15 + 10 = 25 (lupa waktu tunggu)", 'r')], res="40 rim"),
 dict(cat="Penjadwalan Rapat",
      q="Rapat 1 jam harus dihadiri tiga pejabat. Waktu luang: Pak Anton 09.00-12.00 dan 14.00-16.00; Bu Rina 10.00-11.30 "
        "dan 13.00-15.00; Pak Dedi 08.00-10.30 dan 14.00-17.00. Waktu rapat yang memungkinkan adalah ...",
      n_soal="Rapat satu jam harus dihadiri tiga pejabat. Waktu luang Pak Anton pukul sembilan sampai dua belas, dan pukul empat belas sampai enam belas. "
             "Bu Rina pukul sepuluh sampai sebelas tiga puluh, dan pukul tiga belas sampai lima belas. Pak Dedi pukul delapan sampai sepuluh tiga puluh, "
             "dan pukul empat belas sampai tujuh belas. Waktu rapat yang memungkinkan adalah?",
      opts=["09.00-10.00", "10.00-11.00", "13.00-14.00", "14.00-15.00", "14.30-15.30"],
      ans=3, trik="Cari irisan waktu ketiganya",
      steps=[("Pagi: irisan ketiganya hanya 10.00-10.30", 'n'), ("30 menit » tidak cukup untuk rapat 1 jam", 'r'),
             ("Siang: Anton & Rina sama-sama luang 14.00-15.00", 'k'), ("Dedi luang 14.00-17.00 » ikut cocok", 'n'),
             ("Jebakan 14.30-15.30: Rina selesai 15.00", 'r')], res="14.00-15.00"),
 dict(cat="Kerahasiaan Data",
      q="Rekan dari bagian lain meminta Anda mengirimkan daftar NIK dan alamat rumah seluruh pegawai lewat WhatsApp pribadi, "
        "katanya untuk membuat undangan acara kantor. Sikap Anda ...",
      opts=["Mengirim langsung karena sesama pegawai", "Mengirim, tetapi meminta ia tidak menyebarkannya",
            "Menolak sopan, minta permintaan resmi lewat atasan dan kirim hanya data yang perlu", "Menolak dan melaporkannya sebagai pelanggaran",
            "Mengirim sebagian data saja agar tidak terlalu banyak"],
      ans=2, scores=[1, 2, 5, 3, 2], trik="Data pribadi = lewat jalur resmi",
      steps=[("NIK & alamat = data pribadi yang dilindungi", 'k'), ("Kirim via WA pribadi » rawan bocor", 'r'),
             ("Undangan tidak butuh NIK » data berlebihan", 'n'), ("Menolak tetap sopan, tidak menuduh", 'n'),
             ("Arahkan ke permintaan resmi via atasan", 'n')], res="Lewat jalur resmi"),
 dict(cat="Kearsipan Elektronik",
      q="Aplikasi umum bidang kearsipan dinamis yang dikembangkan ANRI untuk mendukung pengelolaan naskah dinas dan arsip "
        "secara elektronik di instansi pemerintah dikenal dengan nama ...",
      n_soal="Aplikasi umum bidang kearsipan dinamis yang dikembangkan A N R I, untuk mendukung pengelolaan naskah dinas dan arsip "
             "secara elektronik di instansi pemerintah, dikenal dengan nama apa?",
      opts=["SIASN", "SRIKANDI", "SIPD", "e-Kinerja", "LAPOR!"],
      ans=1, trik="Kearsipan dinamis + ANRI = SRIKANDI",
      steps=[("Kata kunci: kearsipan dinamis, ANRI", 'k'), ("SIASN » data kepegawaian (BKN)", 'r'),
             ("SIPD » perencanaan & keuangan daerah", 'n'), ("LAPOR! » pengaduan masyarakat", 'n'),
             ("Naskah dinas & arsip elektronik = SRIKANDI", 'n')], res="SRIKANDI"),
 dict(cat="Disposisi Pimpinan",
      q="Sebuah surat undangan rapat koordinasi sudah didisposisikan pimpinan kepada Kasubbag Umum. Kepala unit lain "
        "meminta Anda menyerahkan surat aslinya kepadanya karena merasa lebih berkepentingan. Sikap Anda ...",
      opts=["Menyerahkan surat asli karena jabatannya lebih tinggi", "Membuat salinan dan menyerahkan diam-diam",
            "Menjelaskan surat sudah didisposisikan, dan menyarankan berkoordinasi dengan pimpinan", "Menolak dan mengabaikan permintaannya",
            "Menyerahkan ke keduanya secara bergantian"],
      ans=2, scores=[1, 2, 5, 3, 2], trik="Disposisi pimpinan = pegangan",
      steps=[("Disposisi = perintah resmi alur surat", 'k'), ("Ikut permintaan lain » menyalahi disposisi", 'r'),
             ("Salinan diam-diam » tidak transparan", 'r'), ("Jelaskan dengan sopan dasar disposisinya", 'n'),
             ("Arahkan koordinasi ke pimpinan pemberi disposisi", 'n')], res="Ikuti disposisi"),
    ])

# 8 Des 2026 - YouTube: Formasi Subbagian Tata Usaha (TU)
F['subbag_tu_yt_20261208'] = dict(
    platform='yt', formasi="Subbagian Tata Usaha (TU)", singkat="Subbagian TU",
    info=dict(pendidikan="SLTA s.d. S1 sesuai jabatan (mis. Penata Layanan Operasional, Pengolah Data)",
              instansi="Subbag TU di Kanwil, UPT, sekolah & satker instansi pusat/daerah",
              tugas=["Persuratan & tata naskah dinas", "Administrasi kepegawaian (cuti, kenaikan pangkat)",
                     "Keuangan, perjalanan dinas & BMN", "Urusan rumah tangga kantor & rapat"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S untuk formasi di Subbagian Tata Usaha. "
           "Formasi di Subbag T U ada di kantor wilayah, unit pelaksana teknis, sekolah, dan satuan kerja instansi pusat maupun daerah, "
           "dengan jabatan seperti Penata Layanan Operasional atau Pengolah Data, untuk lulusan S M A sampai S1 sesuai jabatannya. "
           "Tugasnya mengurus persuratan, kepegawaian, keuangan dan perjalanan dinas, barang milik negara, sampai urusan rumah tangga kantor. "
           "Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Subbagian Tata Usaha, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Administrasi Cuti",
      q="Dewi, CPNS yang baru 8 bulan bekerja, mengajukan cuti tahunan 5 hari untuk liburan keluarga. Sebagai petugas "
        "Subbag TU yang memverifikasi berkas, sikap Anda ...",
      opts=["Memproses karena hak cuti tahunan 12 hari", "Memproses tetapi dikurangi menjadi 3 hari",
            "Menjelaskan bahwa ia belum berhak karena belum 1 tahun bekerja", "Menolak tanpa memberi penjelasan",
            "Menyarankan ia tidak masuk saja tanpa surat"],
      ans=2, scores=[2, 1, 5, 3, 1], trik="Cuti tahunan: minimal 1 tahun bekerja",
      steps=[("Syarat cuti tahunan: kerja min 1 tahun terus-menerus", 'k'), ("Dewi baru 8 bulan » belum berhak", 'n'),
             ("Jebakan: hak 12 hari berlaku untuk semua", 'r'), ("Tidak masuk tanpa surat » pelanggaran disiplin", 'r'),
             ("Tolak dengan penjelasan aturan yang jelas", 'n')], res="Jelaskan belum berhak"),
 dict(cat="Hitungan Cuti",
      q="Tahun lalu Pak Hadi hanya memakai 4 hari dari hak cuti tahunannya. Menurut PP 11 Tahun 2017, jumlah cuti tahunan "
        "paling banyak yang dapat ia ambil tahun ini adalah ...",
      n_soal="Tahun lalu Pak Hadi hanya memakai empat hari dari hak cuti tahunannya. Menurut P P sebelas tahun dua ribu tujuh belas, "
             "jumlah cuti tahunan paling banyak yang dapat ia ambil tahun ini adalah?",
      opts=["20 hari kerja", "18 hari kerja", "12 hari kerja", "24 hari kerja", "16 hari kerja"],
      ans=1, trik="Sisa dibawa maksimal 6 hari",
      steps=[("Hak cuti tahunan = 12 hari kerja", 'n'), ("Sisa tahun lalu = 12 - 4 = 8 hari", 'n'),
             ("Aturan: total tahun ini paling lama 18 hari", 'k'), ("Jebakan: 12 + 8 = 20 hari", 'r'),
             ("24 hari » jika 2 tahun berturut tak diambil", 'r')], res="18 hari kerja"),
 dict(cat="Tata Naskah Dinas",
      q="Kepala Subbag TU hendak menyampaikan laporan pemakaian anggaran kepada Kepala Kantor di instansi yang sama. "
        "Jenis naskah dinas yang paling tepat digunakan adalah ...",
      opts=["Nota dinas", "Surat dinas", "Surat edaran", "Surat keputusan", "Pengumuman"],
      ans=0, trik="Internal satu instansi = nota dinas",
      steps=[("Kata kunci: komunikasi di INSTANSI YANG SAMA", 'k'), ("Nota dinas » antarpejabat internal", 'n'),
             ("Surat dinas » umumnya ke pihak luar instansi", 'r'), ("Surat edaran/pengumuman » untuk banyak pihak", 'n'),
             ("Surat keputusan » menetapkan kebijakan", 'r')], res="Nota dinas"),
 dict(cat="Surat Keluar",
      q="Pimpinan menanyakan bukti bahwa surat undangan rapat sudah benar-benar diterima oleh dinas lain. Dokumen yang "
        "Anda tunjukkan adalah ...",
      opts=["Buku agenda surat masuk", "Lembar disposisi", "Kartu kendali surat masuk", "Buku ekspedisi yang ditandatangani penerima",
            "Arsip konsep surat"],
      ans=3, trik="Bukti terima surat keluar = ekspedisi",
      steps=[("Kata kunci: bukti surat KELUAR sudah diterima", 'k'), ("Agenda & kartu kendali masuk » surat masuk", 'r'),
             ("Disposisi » instruksi pimpinan", 'r'), ("Ekspedisi » ada paraf/tanda tangan penerima", 'n'),
             ("Jawaban: buku ekspedisi", 'n')], res="Buku ekspedisi"),
 dict(cat="Hitungan Anggaran",
      q="Pagu belanja barang Subbag TU tahun ini Rp400 juta. Hingga akhir November realisasinya Rp340 juta. "
        "Persentase anggaran yang BELUM terserap adalah ...",
      n_soal="Pagu belanja barang Subbag T U tahun ini empat ratus juta rupiah. Hingga akhir November realisasinya tiga ratus empat puluh juta rupiah. "
             "Persentase anggaran yang belum terserap adalah?",
      opts=["85%", "60%", "17,6%", "6%", "15%"],
      ans=4, trik="Sisa dibagi PAGU",
      steps=[("Sisa = 400 - 340 = Rp60 juta", 'n'), ("Bagi dengan pagu: 60 : 400", 'k'),
             ("60 : 400 = 0,15 = 15%", 'n'), ("Jebakan: 85% itu realisasi", 'r'),
             ("Jebakan: 60 : 340 = 17,6% (pembagi salah)", 'r')], res="15%"),
 dict(cat="Perjalanan Dinas",
      q="Pegawai dinas luar kota 3 hari 2 malam. Uang harian Rp430.000/hari, hotel Rp600.000/malam, dan tiket pulang-pergi "
        "Rp1.200.000. Total biaya perjalanan dinasnya adalah ...",
      n_soal="Seorang pegawai dinas luar kota tiga hari dua malam. Uang harian empat ratus tiga puluh ribu rupiah per hari, hotel enam ratus ribu rupiah per malam, "
             "dan tiket pulang pergi satu juta dua ratus ribu rupiah. Total biaya perjalanan dinasnya adalah?",
      opts=["Rp4.290.000", "Rp3.690.000", "Rp3.290.000", "Rp2.490.000", "Rp3.260.000"],
      ans=1, trik="Hotel dihitung per MALAM",
      steps=[("Uang harian = 3 x 430.000 = 1.290.000", 'n'), ("Hotel = 2 malam x 600.000 = 1.200.000", 'k'),
             ("Tiket PP = 1.200.000", 'n'), ("Total = Rp3.690.000", 'n'),
             ("Jebakan: hotel 3 malam » Rp4.290.000", 'r')], res="Rp3.690.000"),
 dict(cat="Barang Milik Negara",
      q="Saat inventarisasi, Anda menemukan beberapa laptop kantor rusak berat dan tidak dapat diperbaiki lagi. "
        "Tindakan yang paling tepat adalah ...",
      opts=["Membuangnya ke tempat sampah", "Membagikan kepada pegawai yang mau", "Menjualnya sendiri lalu uangnya untuk kas kantor",
            "Menyimpan di gudang tanpa dicatat", "Mencatat kondisinya dan mengusulkan penghapusan BMN sesuai prosedur"],
      ans=4, scores=[1, 1, 2, 3, 5], trik="BMN rusak: catat lalu usulkan hapus",
      steps=[("Laptop kantor = Barang Milik Negara", 'k'), ("Dibuang/dibagi » BMN hilang tanpa dasar", 'r'),
             ("Dijual sendiri » melanggar pengelolaan BMN", 'r'), ("Disimpan tanpa catat » data BMN tidak akurat", 'n'),
             ("Catat kondisi + usulkan penghapusan", 'n')], res="Usulkan penghapusan BMN"),
 dict(cat="Notulen Rapat",
      q="Setelah rapat, seorang peserta meminta Anda sebagai notulis mengubah salah satu keputusan dalam notulen agar sesuai "
        "keinginannya, padahal keputusan itu sudah disepakati forum. Sikap Anda ...",
      opts=["Mengubahnya karena ia pejabat senior", "Menghapus keputusan itu dari notulen",
            "Menolak sopan dan menyarankan ia menyampaikannya ke pimpinan rapat", "Mengubah lalu meminta maaf ke peserta lain",
            "Membiarkan dan tidak membagikan notulen"],
      ans=2, scores=[1, 1, 5, 2, 2], trik="Notulen = catatan apa adanya",
      steps=[("Notulen mencatat keputusan forum, apa adanya", 'k'), ("Mengubah/menghapus » manipulasi dokumen", 'r'),
             ("Tidak dibagikan » tindak lanjut terhambat", 'r'), ("Perubahan hanya lewat pimpinan rapat", 'n'),
             ("Tolak sopan + arahkan ke pimpinan rapat", 'n')], res="Arahkan ke pimpinan rapat"),
 dict(cat="Disiplin Pegawai",
      q="Pagi hari, rekan satu ruangan mengirim pesan meminta Anda mengisikan presensi elektroniknya karena ia masih "
        "di jalan dan akan terlambat. Sikap Anda ...",
      opts=["Menolak dan menyarankan ia mengikuti prosedur keterlambatan", "Mengisikan karena hanya sekali",
            "Mengisikan asal ia mentraktir makan siang", "Melaporkannya ke pimpinan tanpa membalas pesannya",
            "Mengabaikan pesan tersebut"],
      ans=0, scores=[5, 1, 1, 3, 2], trik="Presensi = data pribadi, tidak boleh dititip",
      steps=[("Titip presensi = memalsukan data kehadiran", 'k'), ("Sekali pun tetap pelanggaran disiplin", 'r'),
             ("Imbalan » menambah unsur gratifikasi", 'r'), ("Lapor tanpa komunikasi » kurang bijak", 'n'),
             ("Tolak + arahkan ke prosedur terlambat", 'n')], res="Tolak & arahkan prosedur"),
 dict(cat="Kenaikan Pangkat",
      q="Sinta menduduki pangkat Penata Muda (III/a) terhitung mulai 1 April 2023. Jika memenuhi syarat kinerja, kenaikan pangkat "
        "reguler berikutnya paling cepat terhitung mulai ...",
      n_soal="Sinta menduduki pangkat Penata Muda, golongan tiga A, terhitung mulai satu April dua ribu dua puluh tiga. Jika memenuhi syarat kinerja, "
             "kenaikan pangkat reguler berikutnya paling cepat terhitung mulai tanggal berapa?",
      opts=["1 April 2025", "1 Oktober 2026", "1 April 2026", "1 April 2027", "1 Oktober 2027"],
      ans=3, trik="Reguler: minimal 4 tahun dalam pangkat",
      steps=[("Kenaikan pangkat reguler: min 4 tahun", 'k'), ("TMT awal: 1 April 2023", 'n'),
             ("1 April 2023 + 4 tahun = 1 April 2027", 'n'), ("Periode kenaikan: April & Oktober", 'n'),
             ("Jebakan: 2 atau 3 tahun » belum cukup", 'r')], res="1 April 2027"),
 dict(cat="Prioritas Pekerjaan",
      q="Pukul 09.00 Anda menerima tiga tugas: bahan paparan pimpinan untuk rapat pukul 10.00, laporan bulanan dengan "
        "tenggat tiga hari lagi, dan permintaan rekan untuk membantu merapikan arsip. Yang Anda kerjakan lebih dulu ...",
      n_soal="Pukul sembilan pagi Anda menerima tiga tugas: bahan paparan pimpinan untuk rapat pukul sepuluh, laporan bulanan dengan "
             "tenggat tiga hari lagi, dan permintaan rekan untuk membantu merapikan arsip. Yang Anda kerjakan lebih dulu adalah?",
      opts=["Bahan paparan rapat pukul 10.00", "Laporan bulanan agar cepat selesai", "Membantu rekan merapikan arsip",
            "Mengerjakan ketiganya bergantian", "Menunggu arahan tertulis pimpinan"],
      ans=0, scores=[5, 3, 2, 2, 1], trik="Paling mendesak + penting dulu",
      steps=[("Bandingkan tenggat & dampak tiap tugas", 'k'), ("Paparan: 1 jam lagi, untuk pimpinan", 'n'),
             ("Laporan bulanan: masih 3 hari", 'n'), ("Bantu arsip: tidak mendesak", 'r'),
             ("Bergantian » paparan berisiko terlambat", 'r')], res="Bahan paparan dulu"),
    ])

# 8 Des 2026 - YouTube: Dokter Spesialis Kedokteran Jiwa / Psikiatri
F['dokter_spkj_yt_20261208'] = dict(
    platform='yt', formasi="Dokter Ahli Pertama - Dokter Spesialis Kedokteran Jiwa (Psikiatri)", singkat="Dokter Spesialis Kedokteran Jiwa",
    info=dict(pendidikan="Dokter Spesialis Kedokteran Jiwa (Sp.KJ) / Psikiatri",
              instansi="RS Jiwa, RSUD, RS vertikal & instansi pemerintah lain",
              tugas=["Diagnosis & terapi gangguan jiwa", "Kegawatdaruratan psikiatri",
                     "Konsultasi & rujukan antar-spesialis", "Rehabilitasi & kesehatan jiwa masyarakat"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Dokter Ahli Pertama, Dokter Spesialis Kedokteran Jiwa atau Psikiatri. "
           "Formasi ini untuk lulusan pendidikan dokter spesialis kedokteran jiwa, dan ditempatkan di rumah sakit jiwa, R S U D, rumah sakit vertikal, maupun instansi pemerintah lain. "
           "Tugasnya mendiagnosis dan menerapi gangguan jiwa, menangani kegawatdaruratan psikiatri, memberi konsultasi antar-spesialis, sampai rehabilitasi dan kesehatan jiwa masyarakat. "
           "Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Dokter Spesialis Kedokteran Jiwa, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Diagnosis Psikotik",
      q="Laki-laki 24 tahun dibawa keluarga karena 3 minggu terakhir mendengar suara yang mengomentari perbuatannya dan yakin "
        "pikirannya disiarkan ke orang lain. Tidak ada gejala afektif menonjol, riwayat zat, atau penyakit organik. Diagnosis paling tepat (PPDGJ-III) ...",
      n_soal="Laki-laki dua puluh empat tahun dibawa keluarga karena tiga minggu terakhir mendengar suara yang mengomentari perbuatannya, "
             "dan yakin pikirannya disiarkan ke orang lain. Tidak ada gejala afektif menonjol, riwayat zat, atau penyakit organik. "
             "Diagnosis paling tepat menurut P P D G J tiga adalah?",
      opts=["Skizofrenia paranoid", "Gangguan psikotik lir-skizofrenia akut", "Gangguan waham menetap",
            "Gangguan skizoafektif", "Episode manik dengan gejala psikotik"],
      ans=1, trik="Gejala skizofrenia < 1 bulan = F23",
      steps=[("Gejala khas skizofrenia: halusinasi komentar, broadcasting", 'n'), ("Skizofrenia butuh durasi minimal 1 bulan", 'k'),
             ("Baru 3 minggu » belum memenuhi skizofrenia", 'r'), ("Tanpa gejala afektif » bukan skizoafektif/manik", 'n'),
             ("Diagnosis: psikotik lir-skizofrenia akut (F23.2)", 'n')], res="Lir-skizofrenia akut"),
 dict(cat="Kegawatdaruratan Psikiatri",
      q="Pasien skizofrenia hari ke-3 mendapat injeksi haloperidol. Kini demam 40 derajat C, kaku seperti pipa besi, berkeringat, "
        "tekanan darah labil, kesadaran menurun, dan CK sangat tinggi. Tindakan paling tepat ...",
      n_soal="Pasien skizofrenia hari ketiga mendapat injeksi haloperidol. Kini demam empat puluh derajat, kaku seperti pipa besi, berkeringat, "
             "tekanan darah labil, kesadaran menurun, dan C K sangat tinggi. Tindakan paling tepat adalah?",
      opts=["Menaikkan dosis haloperidol untuk mengatasi agitasi", "Memberi triheksifenidil dan melanjutkan haloperidol",
            "Menghentikan antipsikotik, terapi suportif intensif, pertimbangkan dantrolen", "Mengganti dengan antipsikotik depot",
            "Memberi antipiretik saja lalu observasi di bangsal"],
      ans=2, trik="Demam + kaku + CK tinggi = NMS",
      steps=[("Demam, rigiditas, otonom labil, CK naik", 'k'), ("Gambaran: Neuroleptic Malignant Syndrome", 'n'),
             ("Menaikkan/mengganti antipsikotik » memperberat", 'r'), ("Triheksifenidil untuk EPS, bukan NMS", 'r'),
             ("Stop antipsikotik + suportif + dantrolen/bromokriptin", 'n')], res="Stop antipsikotik"),
 dict(cat="Psikofarmaka",
      q="Pasien bipolar stabil dengan litium selama 1 tahun. Dua minggu lalu dokter lain menambahkan hidroklorotiazid untuk hipertensi. "
        "Kini ia muntah, tremor kasar, bicara pelo, dan jalan sempoyongan. Penyebab paling mungkin ...",
      n_soal="Pasien bipolar stabil dengan litium selama satu tahun. Dua minggu lalu dokter lain menambahkan hidroklorotiazid untuk hipertensi. "
             "Kini ia muntah, tremor kasar, bicara pelo, dan jalan sempoyongan. Penyebab paling mungkin adalah?",
      opts=["Kekambuhan episode manik", "Efek samping hidroklorotiazid berupa hipokalemia saja",
            "Intoksikasi litium akibat interaksi dengan tiazid", "Sindrom serotonin", "Stroke akibat hipertensi"],
      ans=2, trik="Tiazid menahan litium di tubuh",
      steps=[("Muntah, tremor kasar, ataksia, disartria", 'k'), ("Tanda klasik intoksikasi litium", 'n'),
             ("Tiazid kurangi ekskresi litium » kadar naik", 'n'), ("Sindrom serotonin butuh obat serotonergik", 'r'),
             ("Cek kadar litium, stop litium & tiazid", 'n')], res="Intoksikasi litium"),
 dict(cat="Skizofrenia Resisten",
      q="Pasien skizofrenia tidak membaik setelah dua antipsikotik berbeda dengan dosis dan durasi adekuat serta kepatuhan baik. "
        "Dokter memulai klozapin. Pemeriksaan yang wajib dipantau berkala adalah ...",
      opts=["Kadar prolaktin", "Fungsi tiroid", "Hitung leukosit / neutrofil absolut", "Kadar elektrolit urin", "EEG setiap minggu"],
      ans=2, trik="Klozapin = waspada agranulositosis",
      steps=[("Resisten: gagal 2 antipsikotik adekuat", 'n'), ("Pilihan obat: klozapin", 'n'),
             ("Efek samping fatal: agranulositosis", 'k'), ("Prolaktin » lebih relevan untuk risperidon", 'r'),
             ("Pantau hitung leukosit/ANC berkala", 'n')], res="Leukosit / ANC"),
 dict(cat="Psikiatri Konsultasi-Liaison",
      q="Anda dikonsulkan dari bangsal bedah: pasien 72 tahun hari ke-2 pascaoperasi tiba-tiba gelisah, sulit memusatkan perhatian, "
        "disorientasi, dan gejalanya naik-turun sepanjang hari. Sebelum operasi kognitifnya baik. Langkah utama ...",
      n_soal="Anda dikonsulkan dari bangsal bedah. Pasien tujuh puluh dua tahun, hari kedua pascaoperasi, tiba-tiba gelisah, sulit memusatkan perhatian, "
             "disorientasi, dan gejalanya naik-turun sepanjang hari. Sebelum operasi kognitifnya baik. Langkah utama adalah?",
      opts=["Mendiagnosis demensia dan memberi donepezil", "Mencari dan mengatasi penyebab dasar delirium",
            "Memberi benzodiazepin dosis tinggi agar tenang", "Mengikat pasien sepanjang hari",
            "Memulangkan pasien agar pulih di rumah"],
      ans=1, trik="Akut + fluktuatif + atensi = delirium",
      steps=[("Onset akut, fluktuatif, gangguan atensi", 'k'), ("Diagnosis: delirium pascaoperasi", 'n'),
             ("Demensia » onset perlahan, tidak fluktuatif", 'r'), ("Benzodiazepin dapat memperburuk delirium lansia", 'r'),
             ("Kunci: cari & atasi penyebab (infeksi, obat, elektrolit)", 'n')], res="Atasi penyebab dasar"),
 dict(cat="Skrining Depresi",
      q="Skor PHQ-9 seorang pasien: 3, 2, 2, 3, 1, 2, 2, 1, 1. Berdasarkan interpretasi PHQ-9, derajat gejala depresinya adalah ...",
      n_soal="Skor P H Q sembilan seorang pasien adalah tiga, dua, dua, tiga, satu, dua, dua, satu, satu. "
             "Berdasarkan interpretasi P H Q sembilan, derajat gejala depresinya adalah?",
      opts=["Minimal", "Ringan", "Sedang", "Sedang-berat", "Berat"],
      ans=3, trik="Jumlahkan, lalu cocokkan rentang",
      steps=[("Jumlah: 3+2+2+3+1+2+2+1+1 = 17", 'k'), ("0-4 minimal, 5-9 ringan, 10-14 sedang", 'n'),
             ("15-19 sedang-berat, 20-27 berat", 'n'), ("Jebakan: salah jumlah » pilih 'sedang'", 'r'),
             ("Skor 17 » sedang-berat", 'n')], res="Sedang-berat"),
 dict(cat="Gangguan Penggunaan Alkohol",
      q="Pasien rawat inap hari ke-3 yang sebelumnya minum alkohol setiap hari menjadi gelisah, tremor, takikardia, berkeringat, "
        "melihat serangga di dinding, dan disorientasi. Terapi farmakologis lini pertama ...",
      n_soal="Pasien rawat inap hari ketiga, yang sebelumnya minum alkohol setiap hari, menjadi gelisah, tremor, takikardia, berkeringat, "
             "melihat serangga di dinding, dan disorientasi. Terapi farmakologis lini pertama adalah?",
      opts=["Haloperidol dosis tinggi saja", "Benzodiazepin (mis. diazepam) disertai tiamin", "Naltrekson",
            "Disulfiram", "Fluoksetin"],
      ans=1, trik="Withdrawal alkohol = benzodiazepin",
      steps=[("Henti alkohol + otonom + halusinasi + disorientasi", 'k'), ("Gambaran: delirium tremens", 'n'),
             ("Benzodiazepin = lini pertama", 'n'), ("Tiamin cegah ensefalopati Wernicke", 'n'),
             ("Naltrekson/disulfiram » terapi rumatan, bukan akut", 'r')], res="Benzodiazepin + tiamin"),
 dict(cat="Etika & Rekam Medis",
      q="Seseorang yang mengaku penyidik menelepon dan meminta Anda mengirim hasil pemeriksaan kejiwaan seorang pasien lewat WhatsApp "
        "untuk keperluan perkara. Sikap Anda ...",
      opts=["Mengirim karena untuk kepentingan hukum", "Mengirim ringkasan singkat saja",
            "Menolak sopan, meminta permintaan tertulis resmi sesuai prosedur RS", "Menutup telepon tanpa penjelasan",
            "Meminta perawat yang mengirimkannya"],
      ans=2, scores=[1, 2, 5, 3, 1], trik="Rahasia medis = jalur resmi tertulis",
      steps=[("Rekam medis & hasil periksa = rahasia kedokteran", 'k'), ("Identitas penelepon belum terverifikasi", 'n'),
             ("Kirim via WA » berisiko bocor & melanggar", 'r'), ("Membuka rahasia untuk hukum perlu permintaan resmi", 'n'),
             ("Arahkan ke surat resmi & prosedur RS", 'n')], res="Minta surat resmi"),
 dict(cat="Terapi Depresi",
      q="Pasien depresi mulai fluoksetin 20 mg. Seminggu kemudian ia kontrol dan berkata obatnya tidak bekerja karena masih sedih, "
        "tanpa efek samping berarti dan tanpa pikiran menyakiti diri. Tindakan paling tepat ...",
      n_soal="Pasien depresi mulai fluoksetin dua puluh miligram. Seminggu kemudian ia kontrol dan berkata obatnya tidak bekerja karena masih sedih, "
             "tanpa efek samping berarti dan tanpa pikiran menyakiti diri. Tindakan paling tepat adalah?",
      opts=["Menghentikan fluoksetin dan ganti golongan lain", "Menambah antipsikotik",
            "Edukasi bahwa efek antidepresan butuh 2-4 minggu, lanjutkan dosis", "Menggandakan dosis setiap hari",
            "Merujuk untuk terapi elektrokonvulsif"],
      ans=2, trik="Antidepresan: sabar 2-4 minggu",
      steps=[("Baru 1 minggu terapi", 'k'), ("Respons SSRI umumnya mulai 2-4 minggu", 'n'),
             ("Ganti obat sekarang » terlalu dini", 'r'), ("Tanpa efek samping & tanpa risiko akut", 'n'),
             ("Edukasi, lanjutkan, evaluasi berkala", 'n')], res="Edukasi & lanjutkan"),
 dict(cat="Gangguan Cemas",
      q="Perempuan 28 tahun berulang kali tiba-tiba berdebar, sesak, gemetar, dan takut mati; serangan memuncak dalam beberapa menit. "
        "EKG dan laboratorium normal. Sebulan terakhir ia takut serangan datang lagi. Diagnosis dan terapi jangka panjang ...",
      n_soal="Perempuan dua puluh delapan tahun berulang kali tiba-tiba berdebar, sesak, gemetar, dan takut mati. Serangan memuncak dalam beberapa menit. "
             "E K G dan laboratorium normal. Sebulan terakhir ia takut serangan datang lagi. Diagnosis dan terapi jangka panjang yang tepat adalah?",
      opts=["Gangguan cemas menyeluruh; benzodiazepin jangka panjang", "Gangguan panik; SSRI dan terapi kognitif perilaku",
            "Fobia sosial; beta bloker saat tampil", "Gangguan somatisasi; rujuk kardiologi", "Gangguan panik; alprazolam seumur hidup"],
      ans=1, trik="Serangan mendadak berulang = panik",
      steps=[("Serangan mendadak, puncak dalam menit, berulang", 'k'), ("Organik disingkirkan, ada cemas antisipatif", 'n'),
             ("Diagnosis: gangguan panik", 'n'), ("Benzodiazepin jangka panjang » risiko ketergantungan", 'r'),
             ("Lini pertama: SSRI + CBT", 'n')], res="Panik; SSRI + CBT"),
 dict(cat="Kesehatan Jiwa Masyarakat",
      q="Saat kunjungan bersama puskesmas, Anda menemukan pasien skizofrenia yang dipasung keluarganya selama 2 tahun karena "
        "pernah mengamuk. Keluarga takut ia kambuh bila dilepas. Langkah paling tepat ...",
      n_soal="Saat kunjungan bersama puskesmas, Anda menemukan pasien skizofrenia yang dipasung keluarganya selama dua tahun karena "
             "pernah mengamuk. Keluarga takut ia kambuh bila dilepas. Langkah paling tepat adalah?",
      opts=["Membiarkan pasung karena keputusan keluarga", "Langsung melepas pasung tanpa rencana lanjutan",
            "Edukasi keluarga, lepas pasung terencana, terapi & tindak lanjut bersama puskesmas", "Melaporkan keluarga ke polisi",
            "Memberi obat tanpa melepas pasung"],
      ans=2, scores=[1, 3, 5, 2, 2], trik="Bebas pasung + terapi + dukungan keluarga",
      steps=[("Pasung melanggar hak & memperburuk kondisi", 'k'), ("Membiarkan/obat saja » pasung berlanjut", 'r'),
             ("Lepas tanpa rencana » risiko kambuh & dipasung lagi", 'r'), ("Edukasi keluarga + terapi + rawat bila perlu", 'n'),
             ("Tindak lanjut berkala bersama puskesmas", 'n')], res="Lepas pasung terencana"),
    ])

# 9 Des 2026 - Short: Subbagian Tata Usaha (TU) - Plh vs Plt
F['subbag_tu_short_20261209'] = dict(
    platform='short', formasi="Subbagian Tata Usaha (TU)", singkat="Subbagian TU",
    info=dict(pendidikan="SLTA s.d. S1 sesuai jabatan (mis. Penata Layanan Operasional)",
              instansi="Subbag TU di Kanwil, UPT, sekolah & satker pusat/daerah",
              tugas=["Persuratan & tata naskah dinas", "Administrasi kepegawaian",
                     "Keuangan, perjalanan dinas & BMN"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Subbagian Tata Usaha. "
           "Formasi ini ada di kantor wilayah, unit pelaksana teknis, sekolah, dan satuan kerja pusat maupun daerah, untuk lulusan S M A sampai S1 sesuai jabatannya. "
           "Tugasnya mengurus persuratan, kepegawaian, keuangan, dan barang milik negara. Yuk, langsung ke soalnya!",
    n_tutup="Mau latihan ratusan soal C P N S formasi Subbagian Tata Usaha lengkap dengan pembahasan terbaru? Dapatkan di fungsional titik id. Follow untuk soal formasi lainnya!",
    soals=[dict(cat="Tata Naskah Dinas",
        q="Kepala Kantor menjalani cuti tahunan selama 6 hari kerja. Kepala Subbag TU ditunjuk untuk melaksanakan tugas rutinnya. "
          "Surat dinas yang ditandatangani Kepala Subbag TU selama masa itu memakai sebutan ...",
        n_soal="Kepala Kantor menjalani cuti tahunan selama enam hari kerja. Kepala Subbag T U ditunjuk untuk melaksanakan tugas rutinnya. "
               "Surat dinas yang ditandatangani Kepala Subbag T U selama masa itu memakai sebutan apa?",
        opts=["Plt. Kepala Kantor", "Plh. Kepala Kantor", "a.n. Kepala Kantor", "u.b. Kepala Kantor", "Pj. Kepala Kantor"],
        ans=1, trik="Sementara = Plh, Tetap = Plt",
        steps=[("Cuti 6 hari = pejabat berhalangan SEMENTARA", 'k'),
               ("Plh (Pelaksana Harian) » berhalangan sementara", 'n'),
               ("Plt » berhalangan TETAP (pensiun, wafat, kosong)", 'r'),
               ("a.n./u.b. » pelimpahan saat pimpinan tetap bertugas", 'r'),
               ("Dasar: UU 30/2014 & SE BKN 1/SE/I/2021", 'n')],
        res="Plh. Kepala Kantor")],
    yt="Soal CPNS Subbagian TU 2026-2027: Kepala Kantor Cuti, Pakai Plh atau Plt? #Shorts",
    cap="", tags="#soalcpns #subbagiantu #tatausaha #cpns2026 #formasicpns #fungsionalid",
)

# 9 Des 2026 - YouTube: Apoteker Ahli Pertama
F['apoteker_yt_20261209'] = dict(
    platform='yt', formasi="Apoteker Ahli Pertama", singkat="Apoteker",
    info=dict(pendidikan="Profesi Apoteker (S1 Farmasi + profesi) dan STR sesuai pengumuman",
              instansi="RS, puskesmas, dinas kesehatan, BPOM & instansi pemerintah",
              tugas=["Pengelolaan sediaan farmasi & BMHP", "Pengkajian resep & pelayanan informasi obat",
                     "Konseling & pemantauan terapi obat", "Penilaian pemasok & mutu obat"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Apoteker Ahli Pertama. "
           "Formasi ini untuk lulusan profesi apoteker, dan ditempatkan di rumah sakit, puskesmas, dinas kesehatan, B P O M, maupun instansi pemerintah lain. "
           "Tugasnya mengelola sediaan farmasi, mengkaji resep, memberi informasi dan konseling obat, memantau terapi, sampai menilai pemasok dan mutu obat. "
           "Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Apoteker, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Penyimpanan Obat",
      q="Gudang farmasi menerima amoksisilin batch baru dengan tanggal kedaluwarsa Maret 2027, sementara stok lama kedaluwarsa "
        "Desember 2027. Agar tidak ada obat terbuang, prinsip pengeluaran yang tepat adalah ...",
      n_soal="Gudang farmasi menerima amoksisilin batch baru dengan tanggal kedaluwarsa Maret dua ribu dua puluh tujuh, sementara stok lama kedaluwarsa "
             "Desember dua ribu dua puluh tujuh. Agar tidak ada obat terbuang, prinsip pengeluaran yang tepat adalah?",
      opts=["FIFO - batch lama keluar dulu", "FEFO - batch baru keluar dulu", "LIFO - yang terakhir masuk keluar dulu",
            "Keluarkan bergantian per hari", "Keluarkan sesuai urutan abjad"],
      ans=1, trik="Kedaluwarsa duluan, keluar duluan",
      steps=[("Kunci: batch BARU justru kedaluwarsa lebih cepat", 'k'), ("FIFO » batch baru bisa kedaluwarsa di gudang", 'r'),
             ("FEFO = First Expired First Out", 'n'), ("FEFO didahulukan daripada FIFO untuk obat", 'n'),
             ("Keluarkan batch Maret 2027 lebih dulu", 'n')], res="FEFO"),
 dict(cat="Perencanaan Kebutuhan",
      q="Pemakaian rata-rata tablet metformin 500 tablet per bulan. Perencanaan untuk 12 bulan dengan stok pengaman 10% dari kebutuhan, "
        "dan sisa stok saat ini 1.000 tablet. Jumlah yang perlu diadakan (metode konsumsi) adalah ...",
      n_soal="Pemakaian rata-rata tablet metformin lima ratus tablet per bulan. Perencanaan untuk dua belas bulan, dengan stok pengaman sepuluh persen dari kebutuhan, "
             "dan sisa stok saat ini seribu tablet. Jumlah yang perlu diadakan dengan metode konsumsi adalah?",
      opts=["5.000 tablet", "5.600 tablet", "6.000 tablet", "6.600 tablet", "7.600 tablet"],
      ans=1, trik="Kebutuhan + pengaman - sisa stok",
      steps=[("Kebutuhan 12 bulan: 500 x 12 = 6.000", 'n'), ("Stok pengaman 10% x 6.000 = 600", 'n'),
             ("Diadakan = 6.000 + 600 - 1.000", 'k'), ("Jebakan: 6.600 (lupa kurangi sisa stok)", 'r'),
             ("Hasil: 5.600 tablet", 'n')], res="5.600 tablet"),
 dict(cat="Pengkajian Resep",
      q="Pasien rutin minum simvastatin 40 mg. Hari ini ia membawa resep baru klaritromisin untuk infeksi saluran napas. "
        "Saat pengkajian resep, tindakan paling tepat ...",
      n_soal="Pasien rutin minum simvastatin empat puluh miligram. Hari ini ia membawa resep baru klaritromisin untuk infeksi saluran napas. "
             "Saat pengkajian resep, tindakan paling tepat adalah?",
      opts=["Menyerahkan obat karena keduanya sudah diresepkan dokter", "Mengganti sendiri klaritromisin dengan antibiotik lain",
            "Menghubungi dokter: risiko miopati, usulkan alternatif atau jeda simvastatin", "Meminta pasien berhenti minum semua obat",
            "Menurunkan dosis klaritromisin tanpa konfirmasi"],
      ans=2, scores=[2, 1, 5, 1, 1], trik="Interaksi berat = konfirmasi dokter",
      steps=[("Klaritromisin menghambat CYP3A4", 'k'), ("Kadar simvastatin naik » risiko miopati/rabdomiolisis", 'n'),
             ("Mengganti/menurunkan dosis sendiri » di luar wewenang", 'r'), ("Menyerahkan begitu saja » membahayakan pasien", 'r'),
             ("Konfirmasi dokter + usulkan alternatif", 'n')], res="Konfirmasi ke dokter"),
 dict(cat="Penyimpanan Khusus",
      q="Seorang pasien baru menerima insulin pen yang belum dibuka dan akan dipakai minggu depan. Informasi penyimpanan "
        "yang paling tepat adalah ...",
      opts=["Disimpan di freezer agar lebih awet", "Disimpan di lemari es suhu 2-8 derajat C, jangan dibekukan",
            "Disimpan di dekat jendela agar tidak lembap", "Disimpan di dashboard mobil saat bepergian", "Disimpan di suhu ruang di atas 30 derajat C"],
      ans=1, trik="Insulin belum dibuka: kulkas, bukan freezer",
      steps=[("Insulin = sediaan rantai dingin", 'k'), ("Belum dibuka » lemari es 2-8 derajat C", 'n'),
             ("Dibekukan » insulin rusak, jangan dipakai", 'r'), ("Panas & sinar matahari » potensi turun", 'r'),
             ("Setelah dipakai: ikuti suhu & batas hari di label", 'n')], res="Lemari es 2-8 derajat C"),
 dict(cat="Perhitungan Dosis",
      q="Dokter meresepkan sirup parasetamol 120 mg/5 mL untuk anak dengan berat badan 12 kg, dosis 10 mg/kgBB per kali minum. "
        "Volume sirup yang diberikan setiap kali minum adalah ...",
      n_soal="Dokter meresepkan sirup parasetamol seratus dua puluh miligram per lima mililiter untuk anak dengan berat badan dua belas kilogram, "
             "dosis sepuluh miligram per kilogram berat badan per kali minum. Volume sirup yang diberikan setiap kali minum adalah?",
      opts=["2,5 mL", "5 mL", "7,5 mL", "10 mL", "12 mL"],
      ans=1, trik="Dosis mg dulu, baru ubah ke mL",
      steps=[("Dosis = 10 mg x 12 kg = 120 mg", 'n'), ("Kekuatan sirup: 120 mg dalam 5 mL", 'k'),
             ("120 mg » tepat 5 mL", 'n'), ("Jebakan: 12 mL (mengira mg = mL)", 'r'),
             ("Gunakan sendok takar, bukan sendok makan", 'n')], res="5 mL"),
 dict(cat="Narkotika & Psikotropika",
      q="Instalasi farmasi wajib melaporkan pemasukan dan penggunaan narkotika serta psikotropika melalui SIPNAP. "
        "Laporan tersebut disampaikan ...",
      n_soal="Instalasi farmasi wajib melaporkan pemasukan dan penggunaan narkotika serta psikotropika melalui SIPNAP. "
             "Laporan tersebut disampaikan kapan?",
      opts=["Setiap tahun, paling lambat Januari", "Setiap triwulan", "Setiap bulan, paling lambat tanggal 10 bulan berikutnya",
            "Setiap minggu", "Hanya bila ada pemeriksaan BPOM"],
      ans=2, trik="Narkotika-psikotropika: laporan bulanan",
      steps=[("Kata kunci: pelaporan narkotika & psikotropika", 'k'), ("Dilaporkan rutin setiap bulan", 'n'),
             ("Batas: tanggal 10 bulan berikutnya", 'n'), ("Tahunan/triwulan » terlalu jarang", 'r'),
             ("Laporan via SIPNAP", 'n')], res="Bulanan, maks tgl 10"),
 dict(cat="Farmakovigilans",
      q="Dua hari setelah mulai minum obat baru, pasien rawat jalan datang dengan ruam kemerahan dan gatal di seluruh badan. "
        "Sebagai apoteker, langkah paling tepat ...",
      opts=["Menyarankan pasien tetap minum karena ruam akan hilang sendiri", "Langsung mengganti obatnya dengan obat lain",
            "Menilai keluhan, koordinasi dengan dokter, mendokumentasikan dan melaporkan ESO ke e-MESO", "Menyuruh pasien membeli salep sendiri",
            "Mencatat keluhan tanpa tindak lanjut"],
      ans=2, scores=[1, 2, 5, 2, 3], trik="Curiga ESO: nilai, koordinasi, laporkan",
      steps=[("Ruam setelah obat baru » curiga efek samping", 'k'), ("Membiarkan » reaksi bisa memberat", 'r'),
             ("Ganti obat sendiri » di luar wewenang", 'r'), ("Koordinasi dokter untuk keputusan terapi", 'n'),
             ("Dokumentasi + lapor ESO ke BPOM (e-MESO)", 'n')], res="Lapor ESO"),
 dict(cat="Konseling Obat",
      q="Pasien yang mendapat amoksisilin selama 5 hari datang di hari ketiga dan berkata ingin berhenti minum karena demamnya "
        "sudah turun. Sikap Anda ...",
      opts=["Menyetujui karena gejala sudah hilang", "Menyarankan sisa obat disimpan untuk sakit berikutnya",
            "Edukasi agar antibiotik dihabiskan sesuai durasi resep dan jelaskan alasannya", "Menyarankan dosis dikurangi setengah",
            "Menyarankan diganti antibiotik lain"],
      ans=2, scores=[1, 1, 5, 2, 2], trik="Antibiotik: habiskan sesuai resep",
      steps=[("Membaik bukan berarti infeksi sudah tuntas", 'k'), ("Berhenti dini » risiko kambuh & resistensi", 'n'),
             ("Menyimpan sisa antibiotik » swamedikasi keliru", 'r'), ("Mengurangi dosis » kadar tidak efektif", 'r'),
             ("Edukasi kepatuhan sesuai durasi resep", 'n')], res="Habiskan sesuai resep"),
 dict(cat="Penilaian Pemasok",
      q="Seorang sales menawarkan obat ke instalasi farmasi dengan harga 30% lebih murah, tetapi tidak dapat menunjukkan izin "
        "PBF dan dokumen asal-usul obat. Sikap Anda ...",
      n_soal="Seorang sales menawarkan obat ke instalasi farmasi dengan harga tiga puluh persen lebih murah, tetapi tidak dapat menunjukkan izin P B F "
             "dan dokumen asal-usul obat. Sikap Anda ...",
      opts=["Membeli karena menghemat anggaran", "Membeli sedikit dulu untuk dicoba",
            "Menolak, hanya mengadakan dari PBF resmi yang memenuhi CDOB", "Membeli asal ada kuitansi",
            "Meminta diskon lebih besar"],
      ans=2, scores=[1, 1, 5, 1, 1], trik="Tanpa izin & dokumen = tolak",
      steps=[("Penilaian pemasok = tugas Apoteker Ahli Pertama", 'k'), ("Tanpa izin PBF » berisiko obat palsu/ilegal", 'r'),
             ("Harga murah tidak menjamin mutu", 'r'), ("Pengadaan hanya dari PBF resmi (CDOB)", 'n'),
             ("Tolak & laporkan bila perlu", 'n')], res="Tolak, pakai PBF resmi"),
 dict(cat="Analisis Pengendalian",
      q="Hasil analisis menunjukkan sekitar 15% item obat menyerap sekitar 75% total nilai anggaran obat rumah sakit. "
        "Dalam analisis ABC, kelompok obat tersebut termasuk ...",
      n_soal="Hasil analisis menunjukkan sekitar lima belas persen item obat menyerap sekitar tujuh puluh lima persen total nilai anggaran obat rumah sakit. "
             "Dalam analisis A B C, kelompok obat tersebut termasuk apa?",
      opts=["Kelompok A", "Kelompok B", "Kelompok C", "Kelompok Vital", "Kelompok Non-esensial"],
      ans=0, trik="Item sedikit, nilai besar = A",
      steps=[("Analisis ABC berdasar nilai investasi/anggaran", 'k'), ("A: item sedikit, serap nilai terbesar", 'n'),
             ("C: item banyak, nilai kecil", 'n'), ("Vital/Non-esensial » itu analisis VEN", 'r'),
             ("15% item, 75% nilai » Kelompok A", 'n')], res="Kelompok A"),
 dict(cat="Pengelolaan Obat Rusak",
      q="Saat stok opname, Anda menemukan beberapa kotak obat yang sudah kedaluwarsa masih tercampur dengan stok layak pakai. "
        "Tindakan paling tepat ...",
      opts=["Membiarkan karena jumlahnya sedikit", "Membuangnya ke tempat sampah umum",
            "Memisahkan, mencatat, lalu memusnahkan sesuai prosedur dengan berita acara", "Membagikan gratis kepada pasien",
            "Mengembalikan ke rak agar segera habis"],
      ans=2, scores=[1, 2, 5, 1, 1], trik="Kedaluwarsa: pisahkan, catat, musnahkan resmi",
      steps=[("Obat kedaluwarsa tidak boleh beredar", 'k'), ("Diberikan ke pasien » membahayakan", 'r'),
             ("Buang ke sampah umum » mencemari & bisa disalahgunakan", 'r'), ("Pisahkan & catat di kartu stok", 'n'),
             ("Musnahkan sesuai prosedur + berita acara", 'n')], res="Pisahkan & musnahkan"),
    ])

# 9 Des 2026 - YouTube: Pengawas Jaminan Produk Halal (Kemenag)
F['pengawas_jph_yt_20261209'] = dict(
    platform='yt', formasi="Pengawas Jaminan Produk Halal", singkat="Pengawas JPH",
    info=dict(pendidikan="S-1/D-IV sesuai kualifikasi pada pengumuman resmi",
              instansi="Kementerian Agama (Kanwil & Kankemenag) - bidang Jaminan Produk Halal",
              tugas=["Mengawasi kepatuhan pelaku usaha", "Membina & memantau penerapan JPH",
                     "Memeriksa sertifikat & label halal", "Menindaklanjuti pengaduan masyarakat"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Pengawas Jaminan Produk Halal di Kementerian Agama. "
           "Formasi ini untuk lulusan S1 atau D4 sesuai kualifikasi di pengumuman resmi, dan ditempatkan di kantor wilayah serta kantor Kementerian Agama kabupaten kota. "
           "Tugasnya mengawasi kepatuhan pelaku usaha, membina penerapan jaminan produk halal, memeriksa sertifikat dan label halal, serta menindaklanjuti pengaduan masyarakat. "
           "Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Pengawas Jaminan Produk Halal, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Produk Bahan Haram",
      q="Pak Yohan menjual sosis berbahan daging babi di tokonya. Menurut UU Jaminan Produk Halal, kewajiban Pak Yohan "
        "terkait produk tersebut adalah ...",
      opts=["Mengajukan sertifikat halal", "Menghentikan penjualan sosis", "Mendaftarkan produk ke LPH",
            "Mencantumkan keterangan tidak halal pada produk", "Tidak ada kewajiban apa pun"],
      ans=3, trik="Bahan haram: dikecualikan, tapi wajib keterangan tidak halal",
      steps=[("Kata kunci: produk dari bahan HARAM", 'k'), ("Dikecualikan dari kewajiban sertifikat halal", 'n'),
             ("Wajib cantumkan keterangan tidak halal", 'n'), ("Jebakan: harus berhenti dijual", 'r'),
             ("Jebakan: bebas tanpa kewajiban apa pun", 'r')], res="Keterangan tidak halal"),
 dict(cat="Masa Berlaku Sertifikat",
      q="Sertifikat halal sebuah produk roti terbit pada tahun 2023. Menurut ketentuan setelah UU Cipta Kerja, sertifikat "
        "tersebut berlaku ...",
      opts=["Selama 4 tahun sejak terbit", "Selama tidak ada perubahan komposisi bahan dan/atau proses produk halal",
            "Selama 2 tahun lalu wajib diaudit ulang", "Sampai pemilik usaha berganti", "Selama 5 tahun sejak terbit"],
      ans=1, trik="Berlaku selama bahan & proses tidak berubah",
      steps=[("Aturan lama: berlaku 4 tahun", 'r'), ("UU Cipta Kerja mengubah ketentuan ini", 'k'),
             ("Kini berlaku sejak diterbitkan BPJPH", 'n'), ("Tetap berlaku selama bahan & PPH tidak berubah", 'n'),
             ("Jebakan: 4 tahun » aturan lama", 'r')], res="Selama tidak ada perubahan"),
 dict(cat="Alur Sertifikasi",
      q="Dalam alur sertifikasi halal reguler, pihak yang menerbitkan sertifikat halal adalah ...",
      n_soal="Dalam alur sertifikasi halal reguler, pihak yang menerbitkan sertifikat halal adalah?",
      opts=["Badan Penyelenggara Jaminan Produk Halal (BPJPH)", "Lembaga Pemeriksa Halal (LPH)", "Majelis Ulama Indonesia (MUI)",
            "Badan Pengawas Obat dan Makanan (BPOM)", "Dinas Kesehatan kabupaten/kota"],
      ans=0, trik="LPH periksa, MUI fatwa, BPJPH terbitkan",
      steps=[("Urutkan alur sertifikasi halal", 'k'), ("LPH » memeriksa/menguji produk", 'n'),
             ("MUI » menetapkan fatwa kehalalan", 'n'), ("BPJPH » menerbitkan sertifikat", 'n'),
             ("Jebakan: MUI atau BPOM yang menerbitkan", 'r')], res="BPJPH"),
 dict(cat="Skema Self Declare",
      q="Bu Lina, pelaku usaha mikro, membuat keripik singkong dengan bahan yang sudah dipastikan halal dan proses sederhana. "
        "Skema sertifikasi halal yang paling sesuai adalah ...",
      opts=["Reguler dengan audit lengkap LPH", "Tidak perlu sertifikat karena usaha mikro",
            "Pernyataan pelaku usaha (self declare) dengan pendampingan PPH", "Cukup surat keterangan dari kelurahan",
            "Mencetak logo halal sendiri"],
      ans=2, trik="UMK + bahan pasti halal = self declare",
      steps=[("Kata kunci: usaha MIKRO, bahan pasti halal", 'k'), ("Skema: pernyataan pelaku usaha", 'n'),
             ("Didampingi Pendamping Proses Produk Halal", 'n'), ("Jebakan: usaha mikro bebas kewajiban", 'r'),
             ("Logo halal tidak boleh dicetak sendiri", 'r')], res="Self declare + PPH"),
 dict(cat="Titik Kritis Bahan",
      q="Saat memeriksa daftar bahan sebuah produk permen, bahan yang paling perlu ditelusuri asal-usul kehalalannya adalah ...",
      opts=["Air", "Garam", "Pewarna dari kunyit segar", "Tepung beras", "Gelatin"],
      ans=4, trik="Bahan turunan hewan = titik kritis",
      steps=[("Cari bahan yang bisa berasal dari hewan", 'k'), ("Gelatin bisa dari babi atau sapi", 'n'),
             ("Jika sapi » perlu cek penyembelihannya", 'n'), ("Air, garam, beras » tidak kritis", 'r'),
             ("Kunyit segar » bahan nabati", 'r')], res="Gelatin"),
 dict(cat="Pengawasan Lapangan",
      q="Saat pengawasan di restoran bersertifikat halal, Anda menemukan penggorengan yang sama dipakai untuk menggoreng "
        "produk halal dan produk berbahan babi. Temuan ini melanggar kewajiban ...",
      opts=["Mencantumkan label halal", "Memisahkan alat pengolahan produk halal dan tidak halal",
            "Memperbarui sertifikat tiap tahun", "Mendaftarkan karyawan baru", "Membayar biaya sertifikasi"],
      ans=1, trik="Alat bersama = kontaminasi, wajib dipisah",
      steps=[("Kata kunci: alat yang SAMA", 'k'), ("Pelaku usaha wajib menjaga kehalalan", 'n'),
             ("Wajib memisahkan alat, lokasi & penyimpanan", 'n'), ("Bukan soal label atau biaya", 'r'),
             ("Jebakan: sertifikat diperbarui tiap tahun", 'r')], res="Kewajiban memisahkan alat"),
 dict(cat="Perubahan Bahan",
      q="Sebuah pabrik biskuit bersertifikat halal mengganti pemasok bahan perisa dengan merek baru. Tindakan yang "
        "seharusnya dilakukan pelaku usaha adalah ...",
      opts=["Melaporkan perubahan komposisi bahan kepada BPJPH", "Tidak perlu apa-apa karena sertifikat sudah terbit",
            "Mengganti label halal dengan versi baru", "Cukup memberi tahu konsumen lewat media sosial",
            "Menunggu pengawas datang memeriksa"],
      ans=0, trik="Bahan berubah = wajib lapor",
      steps=[("Sertifikat berlaku selama bahan tidak berubah", 'k'), ("Ganti pemasok = perubahan komposisi", 'n'),
             ("Wajib dilaporkan kepada BPJPH", 'n'), ("Jebakan: sertifikat sudah terbit, aman", 'r'),
             ("Menunggu pengawas » tidak proaktif", 'r')], res="Lapor ke BPJPH"),
 dict(cat="Analisis Kepatuhan",
      q="Selama satu semester, tim Anda mengawasi 240 pelaku usaha bersertifikat halal. Sebanyak 36 di antaranya ditemukan "
        "tidak patuh. Tingkat kepatuhan pelaku usaha adalah ...",
      n_soal="Selama satu semester, tim Anda mengawasi dua ratus empat puluh pelaku usaha bersertifikat halal. Sebanyak tiga puluh enam di antaranya "
             "ditemukan tidak patuh. Tingkat kepatuhan pelaku usaha adalah?",
      opts=["15%", "36%", "85%", "80%", "90%"],
      ans=2, trik="Kepatuhan = yang PATUH dibagi total",
      steps=[("Yang patuh = 240 - 36 = 204", 'n'), ("Kepatuhan = patuh : total", 'k'),
             ("204 : 240 = 0,85 = 85%", 'n'), ("Jebakan: 36 : 240 = 15% (itu ketidakpatuhan)", 'r'),
             ("Jebakan: 36% » angka mentah", 'r')], res="85%"),
 dict(cat="Perencanaan Pengawasan",
      q="Target pengawasan sebuah kantor tahun depan 480 objek dan dibagi rata kepada 4 Pengawas JPH. Jika pengawasan "
        "dilakukan merata selama 12 bulan, tiap pengawas harus mengawasi ... objek per bulan.",
      n_soal="Target pengawasan sebuah kantor tahun depan empat ratus delapan puluh objek, dibagi rata kepada empat Pengawas J P H. "
             "Jika pengawasan dilakukan merata selama dua belas bulan, berapa objek per bulan yang harus diawasi tiap pengawas?",
      opts=["40", "120", "30", "20", "10"],
      ans=4, trik="Bagi pengawas dulu, lalu bagi bulan",
      steps=[("Per pengawas = 480 : 4 = 120 per tahun", 'n'), ("Per bulan = 120 : 12", 'k'),
             ("= 10 objek per bulan", 'n'), ("Jebakan: 480 : 12 = 40 (lupa dibagi 4)", 'r'),
             ("Jebakan: 120 » itu target setahun", 'r')], res="10 objek"),
 dict(cat="Integritas Pengawas",
      q="Usai pemeriksaan, pemilik usaha menyelipkan amplop berisi uang dan meminta agar temuan pelanggaran tidak dicatat "
        "dalam laporan. Sikap Anda ...",
      opts=["Menerima lalu mengembalikannya besok", "Menerima karena nilainya kecil", "Tidak mencatat temuan agar usahanya tetap jalan",
            "Menolak, tetap mencatat temuan, dan melaporkan upaya suap", "Menolak tetapi tidak mencatat temuan"],
      ans=3, scores=[2, 1, 1, 5, 2], trik="Tolak, catat temuan, laporkan",
      steps=[("Uang terkait tugas = suap/gratifikasi", 'k'), ("Menerima, sekecil apa pun » pelanggaran", 'r'),
             ("Temuan wajib dicatat apa adanya", 'n'), ("Hilangkan temuan » laporan tidak objektif", 'r'),
             ("Tolak + catat + laporkan", 'n')], res="Tolak, catat, laporkan"),
 dict(cat="Pengaduan Masyarakat",
      q="Masyarakat mengadukan produk sambal kemasan yang mencantumkan logo halal, tetapi diduga belum bersertifikat. "
        "Langkah pertama yang paling tepat adalah ...",
      opts=["Langsung menyita produk dari pasaran", "Memverifikasi data sertifikat produk melalui sistem BPJPH (SIHALAL)",
            "Mengumumkan produk itu palsu di media sosial", "Mengabaikan karena hanya satu aduan",
            "Meminta pelapor membuktikan sendiri"],
      ans=1, scores=[2, 5, 1, 1, 2], trik="Verifikasi data dulu, baru tindak",
      steps=[("Aduan = dugaan, belum fakta", 'k'), ("Cek data sertifikat di sistem resmi", 'n'),
             ("Jika terbukti » tindak lanjut sesuai aturan", 'n'), ("Menyita/mengumumkan tanpa cek » gegabah", 'r'),
             ("Mengabaikan aduan » tidak responsif", 'r')], res="Verifikasi di SIHALAL"),
    ])

# 9 Des 2026 - YouTube: Pengawas Jaminan Produk Halal (Kemenag) - Seri 2 (soal baru)
F['pengawas_jph2_yt_20261209'] = dict(
    platform='yt', formasi="Pengawas Jaminan Produk Halal", singkat="Pengawas JPH",
    info=dict(pendidikan="S-1/D-IV sesuai kualifikasi pada pengumuman resmi",
              instansi="Kementerian Agama (Kanwil & Kankemenag) - bidang Jaminan Produk Halal",
              tugas=["Mengawasi kepatuhan pelaku usaha", "Membina & memantau penerapan JPH",
                     "Memeriksa sertifikat & label halal", "Menindaklanjuti pengaduan masyarakat"]),
    n_buka="Halo, Sahabat Fungsional! Ini seri kedua soal C P N S formasi Pengawas Jaminan Produk Halal di Kementerian Agama. "
           "Formasi ini untuk lulusan S1 atau D4 sesuai kualifikasi di pengumuman resmi, dan ditempatkan di kantor wilayah serta kantor Kementerian Agama kabupaten kota. "
           "Tugasnya mengawasi kepatuhan pelaku usaha, membina penerapan jaminan produk halal, memeriksa sertifikat dan label halal, serta menindaklanjuti pengaduan masyarakat. "
           "Ada sebelas soal baru yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Pengawas Jaminan Produk Halal, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Penyelia Halal",
      q="PT Sinar Rasa akan menunjuk seorang Penyelia Halal untuk mengawasi proses produk halal di pabriknya. Menurut UU "
        "Jaminan Produk Halal, syarat yang wajib dipenuhi Penyelia Halal adalah ...",
      n_soal="PT Sinar Rasa akan menunjuk seorang Penyelia Halal untuk mengawasi proses produk halal di pabriknya. Menurut U U "
             "Jaminan Produk Halal, syarat yang wajib dipenuhi Penyelia Halal adalah?",
      opts=["Bersertifikat auditor halal dari LPH", "Beragama Islam serta memahami syariat tentang kehalalan",
            "Berpendidikan minimal S2 teknologi pangan", "Berstatus pegawai BPJPH", "Berpengalaman kerja minimal 10 tahun"],
      ans=1, trik="Penyelia = di pelaku usaha; Auditor = di LPH",
      steps=[("Penyelia Halal bekerja di pihak pelaku usaha", 'k'), ("Syarat: beragama Islam", 'n'),
             ("Berwawasan luas & paham syariat kehalalan", 'n'), ("Jebakan: auditor halal » itu personel LPH", 'r'),
             ("Jebakan: pegawai BPJPH » bukan pengawas internal", 'r')], res="Islam & paham syariat halal"),
 dict(cat="Rumah Potong Hewan",
      q="Saat pengawasan di sebuah Rumah Potong Hewan, faktor yang paling menentukan kehalalan daging sapi yang dihasilkan adalah ...",
      n_soal="Saat pengawasan di sebuah Rumah Potong Hewan, faktor yang paling menentukan kehalalan daging sapi yang dihasilkan adalah?",
      opts=["Lantai ruang potong selalu bersih", "Berat sapi di atas 300 kg", "Penyembelihan sesuai syariat oleh juru sembelih halal",
            "Daging langsung dimasukkan ke ruang pendingin", "Sapi berasal dari peternakan lokal"],
      ans=2, trik="Hewan halal + sembelih syar'i = daging halal",
      steps=[("Sapi = hewan halal, kuncinya cara sembelih", 'k'), ("Wajib sesuai syariat oleh juru sembelih halal", 'n'),
             ("Disembelih tidak syar'i » daging tidak halal", 'n'), ("Lantai bersih & pendingin » aspek higiene", 'r'),
             ("Berat & asal sapi » tidak terkait kehalalan", 'r')], res="Sembelih syar'i"),
 dict(cat="Nama Produk",
      q="Pelaku usaha mengajukan sertifikasi halal untuk minuman sari apel tanpa alkohol bermerek \"Apple Beer\". "
        "Sikap yang tepat terhadap pengajuan tersebut adalah ...",
      n_soal="Pelaku usaha mengajukan sertifikasi halal untuk minuman sari apel tanpa alkohol bermerek Apple Beer. "
             "Sikap yang tepat terhadap pengajuan tersebut adalah?",
      opts=["Disetujui karena tidak mengandung alkohol", "Disetujui asalkan kemasan berwarna hijau",
            "Tidak dapat disertifikasi halal karena nama mengarah pada khamr", "Disetujui dengan keterangan khusus dewasa",
            "Cukup diganti logo halal ukuran kecil"],
      ans=2, trik="Nama terasosiasi haram = tidak bisa disertifikasi",
      steps=[("Kata kunci: nama \"Beer\"", 'k'), ("Fatwa MUI: nama terkait khamr/babi dilarang", 'n'),
             ("Walau bahannya halal, nama tetap bermasalah", 'n'), ("Jebakan: tanpa alkohol » pasti lolos", 'r'),
             ("Solusi: pelaku usaha mengganti nama produk", 'n')], res="Tidak dapat disertifikasi"),
 dict(cat="Pencantuman Label",
      q="Menurut UU Jaminan Produk Halal, pencantuman label halal pada kemasan produk harus ...",
      n_soal="Menurut U U Jaminan Produk Halal, pencantuman label halal pada kemasan produk harus seperti apa?",
      opts=["Ditempel stiker agar mudah diganti", "Dicetak di bagian dalam kemasan",
            "Mudah dilihat dan dibaca serta tidak mudah dihapus, dilepas, dan dirusak", "Berukuran sama dengan merek produk",
            "Hanya dicantumkan pada kardus distribusi"],
      ans=2, trik="Label: terlihat, terbaca, tidak mudah hilang",
      steps=[("Label halal = informasi bagi konsumen", 'k'), ("Harus mudah dilihat & dibaca", 'n'),
             ("Tidak mudah dihapus, dilepas, dan dirusak", 'n'), ("Jebakan: stiker mudah diganti/dilepas", 'r'),
             ("Di dalam kemasan / kardus » tak terlihat", 'r')], res="Terlihat & tidak mudah rusak"),
 dict(cat="Ruang Lingkup Pengawasan",
      q="Berikut ini yang BUKAN termasuk objek pengawasan Jaminan Produk Halal adalah ...",
      n_soal="Berikut ini, manakah yang bukan termasuk objek pengawasan Jaminan Produk Halal?",
      opts=["Masa berlaku sertifikat halal", "Pencantuman label halal", "Keberadaan Penyelia Halal",
            "Harga jual produk di pasaran", "Pemisahan alat produk halal dan tidak halal"],
      ans=3, trik="Cari yang tak terkait kehalalan",
      steps=[("Soal negatif: cari yang BUKAN", 'k'), ("Sertifikat, label, Penyelia Halal » diawasi", 'n'),
             ("Pemisahan lokasi & alat » diawasi", 'n'), ("Harga jual » ranah perdagangan", 'n'),
             ("Jebakan: memilih opsi yang memang diawasi", 'r')], res="Harga jual produk"),
 dict(cat="Produk Impor",
      q="Sebuah importir mendatangkan cokelat bersertifikat halal dari lembaga halal luar negeri yang telah bekerja sama "
        "saling pengakuan dengan BPJPH. Sebelum diedarkan di Indonesia, produk tersebut wajib ...",
      n_soal="Sebuah importir mendatangkan cokelat bersertifikat halal dari lembaga halal luar negeri yang telah bekerja sama "
             "saling pengakuan dengan B P J P H. Sebelum diedarkan di Indonesia, produk tersebut wajib apa?",
      opts=["Diregistrasi sertifikat halalnya di BPJPH", "Diuji ulang seluruhnya oleh LPH dari awal",
            "Langsung diedarkan tanpa proses apa pun", "Mendapat izin dari dinas perdagangan daerah",
            "Diberi label tidak halal sementara"],
      ans=0, trik="Sertifikat luar negeri (sudah kerja sama) = registrasi",
      steps=[("Kata kunci: lembaga sudah saling pengakuan", 'k'), ("Tidak perlu ajukan sertifikasi dari awal", 'n'),
             ("Tetap wajib registrasi di BPJPH", 'n'), ("Jebakan: langsung edar tanpa proses", 'r'),
             ("Jebakan: diuji ulang LPH dari nol", 'r')], res="Registrasi di BPJPH"),
 dict(cat="Penyucian Fasilitas",
      q="Sebuah pabrik membeli mesin penggiling bekas yang sebelumnya dipakai mengolah daging babi. Agar dapat dipakai untuk "
        "produk halal, mesin tersebut harus ...",
      n_soal="Sebuah pabrik membeli mesin penggiling bekas yang sebelumnya dipakai mengolah daging babi. Agar dapat dipakai untuk "
             "produk halal, mesin tersebut harus diapakan?",
      opts=["Cukup dibilas air panas satu kali", "Dicat ulang dengan warna berbeda", "Didiamkan tiga bulan sebelum dipakai",
            "Disucikan (sertu): dicuci tujuh kali, salah satunya dengan tanah", "Disemprot disinfektan saja"],
      ans=3, trik="Najis babi (mughallazhah) = sertu 7 kali",
      steps=[("Babi = najis berat (mughallazhah)", 'k'), ("Wajib disucikan dengan cara sertu", 'n'),
             ("Dicuci 7 kali, salah satunya dengan tanah", 'n'), ("Air panas / disinfektan » bersih, belum suci", 'r'),
             ("Dicat / didiamkan » tidak menyucikan", 'r')], res="Sertu 7 kali"),
 dict(cat="Analisis Temuan Uji",
      q="Semester I, uji laboratorium menemukan 12 dari 80 sampel produk positif mengandung DNA babi. Semester II, ditemukan "
        "9 dari 60 sampel. Kesimpulan yang tepat tentang persentase temuan adalah ...",
      n_soal="Semester satu, uji laboratorium menemukan dua belas dari delapan puluh sampel produk positif mengandung D N A babi. "
             "Semester dua, ditemukan sembilan dari enam puluh sampel. Apa kesimpulan yang tepat tentang persentase temuan?",
      opts=["Turun 25%", "Turun 3%", "Tetap, yaitu 15%", "Naik 5%", "Turun dari 15% menjadi 12%"],
      ans=2, trik="Bandingkan persentase, bukan jumlah",
      steps=[("Semester I: 12 : 80 = 15%", 'n'), ("Semester II: 9 : 60 = 15%", 'n'),
             ("Persentase temuan TETAP 15%", 'k'), ("Jebakan: 12 » 9 turun 25% (jumlah, bukan %)", 'r'),
             ("Jebakan: selisih 3 sampel dianggap 3%", 'r')], res="Tetap 15%"),
 dict(cat="Kapasitas Pengawasan",
      q="Sebuah kantor punya 3 Pengawas JPH. Tiap pengawas mampu mengawasi 2 objek per hari kerja. Jika bulan depan ada "
        "22 hari kerja dan target 150 objek, maka kekurangan objek yang belum terawasi adalah ...",
      n_soal="Sebuah kantor punya tiga Pengawas J P H. Tiap pengawas mampu mengawasi dua objek per hari kerja. Jika bulan depan ada "
             "dua puluh dua hari kerja dan target seratus lima puluh objek, berapa kekurangan objek yang belum terawasi?",
      opts=["132", "50", "18", "28", "Tidak ada kekurangan"],
      ans=2, trik="Kapasitas = orang x objek/hari x hari",
      steps=[("Kapasitas = 3 x 2 x 22", 'k'), ("= 132 objek per bulan", 'n'),
             ("Kekurangan = 150 - 132 = 18", 'n'), ("Jebakan: 132 » itu kapasitas, bukan kekurangan", 'r'),
             ("Jebakan: lupa dikali jumlah pengawas", 'r')], res="18 objek"),
 dict(cat="Konflik Kepentingan",
      q="Anda ditugaskan mengawasi rumah makan yang ternyata milik sepupu Anda sendiri. Sikap yang paling tepat adalah ...",
      n_soal="Anda ditugaskan mengawasi rumah makan yang ternyata milik sepupu Anda sendiri. Sikap yang paling tepat adalah?",
      opts=["Tetap mengawasi dan memberi kelonggaran", "Menolak tugas tanpa memberi alasan",
            "Menyampaikan konflik kepentingan kepada atasan dan meminta penugasan dialihkan",
            "Mengawasi diam-diam tanpa memberi tahu siapa pun", "Meminta sepupu menyiapkan berkas agar lolos"],
      ans=2, scores=[1, 2, 5, 3, 1], trik="Ada hubungan keluarga = laporkan, minta dialihkan",
      steps=[("Kata kunci: objek milik keluarga", 'k'), ("Ada potensi konflik kepentingan", 'n'),
             ("Sampaikan ke atasan, minta tugas dialihkan", 'n'), ("Memberi kelonggaran » tidak objektif", 'r'),
             ("Menolak tanpa alasan » tidak profesional", 'r')], res="Laporkan & alihkan tugas"),
 dict(cat="Pembinaan UMK",
      q="Saat pengawasan pasar, Anda menemui Pak Darto, pedagang bakso skala mikro yang belum bersertifikat halal karena "
        "tidak memahami prosedurnya. Langkah yang paling tepat adalah ...",
      n_soal="Saat pengawasan pasar, Anda menemui Pak Darto, pedagang bakso skala mikro yang belum bersertifikat halal karena "
             "tidak memahami prosedurnya. Langkah yang paling tepat adalah?",
      opts=["Langsung menutup lapaknya", "Membiarkan karena hanya usaha kecil",
            "Menjelaskan kewajiban halal dan mengarahkan ke program sertifikasi halal gratis yang tersedia",
            "Menyuruhnya mencari informasi sendiri di internet", "Menegurnya di depan pembeli lain"],
      ans=2, scores=[1, 1, 5, 3, 2], trik="Belum paham = bina dulu, arahkan solusi",
      steps=[("Kata kunci: belum paham prosedur", 'k'), ("Pengawas juga berperan membina", 'n'),
             ("Jelaskan kewajiban + arahkan program gratis", 'n'), ("Tutup lapak » represif, tanpa pembinaan", 'r'),
             ("Membiarkan » tidak menjalankan tugas", 'r')], res="Bina & arahkan"),
    ])

# Seri 2: sebar posisi jawaban benar (hindari dominasi C)
def _pindah_jawaban(soal, baru):
    a = soal['ans']
    for k in ('opts', 'scores'):
        if k in soal: soal[k][a], soal[k][baru] = soal[k][baru], soal[k][a]
    soal['ans'] = baru
for _i, _b in {2: 4, 3: 0, 7: 1, 8: 4, 9: 1}.items():
    _pindah_jawaban(F['pengawas_jph2_yt_20261209']['soals'][_i], _b)

# 9 Des 2026 - YouTube: CPNS Kemenlu - Diplomat Ahli Pertama
F['diplomat_kemenlu_yt_20261209'] = dict(
    platform='yt', formasi="Diplomat Ahli Pertama Kemenlu", singkat="Kemenlu",
    info=dict(pendidikan="S1: HI, Hukum, Ekonomi, Komunikasi, Politik, Bahasa Asing, dll.",
              instansi="Kementerian Luar Negeri: kantor pusat & Perwakilan RI di luar negeri",
              tugas=["Mewakili & memperjuangkan kepentingan Indonesia", "Berunding dalam forum bilateral & multilateral",
                     "Melindungi WNI di luar negeri", "Melaporkan & menganalisis perkembangan dunia"]),
    n_buka="Halo, Sahabat Fungsional! Kementerian Luar Negeri membuka seleksi C P N S tahun anggaran dua ribu dua puluh enam, dengan dua ratus delapan puluh lima formasi. "
           "Formasi terbanyak adalah Diplomat Ahli Pertama, sebanyak seratus dua puluh orang, untuk lulusan S1 hubungan internasional, hukum, ekonomi, komunikasi, politik, dan bahasa asing. "
           "Pendaftarannya sampai dua puluh satu Desember. Di tahap S K B, ada tes substansi jabatan, bahasa asing, esai, dan wawancara. "
           "Kita latihan sebelas soal substansi diplomat, dari hukum diplomatik sampai negosiasi. Yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S Kemenlu dan formasi diplomat, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Fungsi Misi Diplomatik",
      q="Menurut Konvensi Wina 1961 tentang Hubungan Diplomatik, berikut ini yang BUKAN termasuk fungsi misi diplomatik adalah ...",
      n_soal="Menurut Konvensi Wina tahun seribu sembilan ratus enam puluh satu tentang Hubungan Diplomatik, berikut ini yang bukan termasuk fungsi misi diplomatik adalah?",
      opts=["Mewakili negara pengirim di negara penerima", "Melindungi kepentingan negara pengirim & warganya",
            "Berunding dengan pemerintah negara penerima", "Melaporkan keadaan negara penerima dengan cara sah",
            "Ikut menentukan kebijakan dalam negeri negara penerima"],
      ans=4, trik="Diplomat mewakili, bukan mengatur negara lain",
      steps=[("Pasal 3: mewakili, melindungi, berunding", 'k'), ("+ melaporkan (cara sah) & memajukan hubungan", 'n'),
             ("Jebakan: 'melaporkan' termasuk, asal sah", 'r'), ("Ikut menentukan kebijakan dalam negeri", 'n'),
             ("» campur tangan urusan dalam negeri", 'r')], res="Ikut tentukan kebijakan"),
 dict(cat="Persona Non Grata",
      q="Negara X menyatakan seorang diplomat Indonesia sebagai persona non grata tanpa menyebutkan alasan. Pernyataan yang paling tepat ...",
      n_soal="Negara X menyatakan seorang diplomat Indonesia sebagai persona non grata tanpa menyebutkan alasan. Pernyataan yang paling tepat adalah?",
      opts=["Tindakan Negara X batal karena tanpa alasan", "Diplomat itu tetap bertugas sampai ada putusan pengadilan",
            "Negara X tidak wajib memberi alasan; Indonesia menarik diplomat tsb", "Indonesia wajib memutus hubungan diplomatik",
            "Diplomat itu langsung kehilangan kekebalannya hari itu juga"],
      ans=2, trik="PNG: tanpa alasan, pengirim memanggil pulang",
      steps=[("Dasar: Pasal 9 Konvensi Wina 1961", 'k'), ("Negara penerima bisa menyatakan kapan saja", 'n'),
             ("Tidak wajib menjelaskan alasan", 'n'), ("Jebakan: tanpa alasan bukan berarti batal", 'r'),
             ("Negara pengirim menarik/mengakhiri tugasnya", 'n')], res="Ditarik, tanpa alasan sah"),
 dict(cat="Kekebalan Diplomatik",
      q="Seorang diplomat asing di Jakarta terlibat kecelakaan lalu lintas yang menimbulkan korban. Agar diplomat itu dapat diadili "
        "di pengadilan Indonesia, mekanisme yang tepat adalah ...",
      n_soal="Seorang diplomat asing di Jakarta terlibat kecelakaan lalu lintas yang menimbulkan korban. Agar diplomat itu dapat diadili "
             "di pengadilan Indonesia, mekanisme yang tepat adalah?",
      opts=["Polisi langsung menahannya karena ada korban", "Penanggalan kekebalan secara tegas oleh negara pengirim",
            "Menunggu masa tugasnya berakhir 1 tahun", "Diplomat itu cukup menyatakan bersedia diadili",
            "Menyita kendaraan dan paspornya"],
      ans=1, trik="Kekebalan milik negara, yang melepas negara",
      steps=[("Diplomat kebal dari yurisdiksi pidana", 'k'), ("Pribadinya tak dapat diganggu gugat/ditahan", 'r'),
             ("Kekebalan dapat ditanggalkan (waiver)", 'n'), ("Yang menanggalkan: negara pengirim, tegas", 'k'),
             ("Bukan sekadar kesediaan pribadi diplomat", 'r')], res="Waiver negara pengirim"),
 dict(cat="Pelindungan WNI",
      q="Seorang WNI ditangkap aparat di negara tempat Anda bertugas dan meminta pihak KBRI dihubungi. Langkah awal Anda yang paling tepat ...",
      n_soal="Seorang W N I ditangkap aparat di negara tempat Anda bertugas, dan meminta pihak K B R I dihubungi. Langkah awal Anda yang paling tepat adalah?",
      opts=["Meminta aparat setempat segera membebaskannya", "Menunggu keluarga WNI tersebut melapor resmi",
            "Membuat pernyataan pers bahwa WNI itu tidak bersalah", "Meminta akses kekonsuleran, mengunjungi, pastikan hak hukumnya",
            "Menyerahkan sepenuhnya kepada aparat tanpa pendampingan"],
      ans=3, scores=[2, 1, 2, 5, 1], trik="Dampingi hak hukum, hormati proses hukum",
      steps=[("Pelindungan WNI = prioritas politik luar negeri", 'k'), ("Konvensi Wina 1963: hak akses kekonsuleran", 'n'),
             ("Minta dibebaskan » intervensi proses hukum", 'r'), ("Pernyataan pers prematur » berisiko", 'r'),
             ("Kunjungi, pastikan pengacara & penerjemah", 'n')], res="Akses kekonsuleran"),
 dict(cat="Politik Luar Negeri",
      q="Politik luar negeri Indonesia bebas aktif. Kebijakan berikut yang paling mencerminkan prinsip AKTIF adalah ...",
      n_soal="Politik luar negeri Indonesia bebas aktif. Kebijakan berikut yang paling mencerminkan prinsip aktif adalah?",
      opts=["Mengirim Kontingen Garuda dalam misi perdamaian PBB", "Menolak bergabung dengan pakta militer mana pun",
            "Menutup diri dari kerja sama ekonomi global", "Selalu mengikuti sikap negara adidaya",
            "Bersikap netral dengan tidak berpendapat apa pun"],
      ans=0, trik="Bebas = tidak memihak, Aktif = ikut berperan",
      steps=[("Bebas: tidak memihak blok kekuatan mana pun", 'n'), ("Aktif: ikut berperan menjaga perdamaian dunia", 'k'),
             ("Tolak pakta militer » itu prinsip BEBAS", 'r'), ("Ikut negara adidaya/menutup diri » bukan bebas aktif", 'r'),
             ("Kontingen Garuda di misi PBB = aktif", 'n')], res="Kontingen Garuda PBB"),
 dict(cat="ASEAN",
      q="Menurut Piagam ASEAN, prinsip dasar pengambilan keputusan di ASEAN adalah ...",
      n_soal="Menurut Piagam ASEAN, prinsip dasar pengambilan keputusan di ASEAN adalah?",
      opts=["Suara terbanyak (voting)", "Hak veto negara pendiri", "Konsultasi dan konsensus",
            "Keputusan Sekretaris Jenderal ASEAN", "Bobot suara sesuai jumlah penduduk"],
      ans=2, trik="ASEAN Way: musyawarah untuk mufakat",
      steps=[("Ciri ASEAN Way: musyawarah & mufakat", 'k'), ("Piagam ASEAN: konsultasi dan konsensus", 'n'),
             ("Voting mayoritas » bukan cara ASEAN", 'r'), ("Tidak ada hak veto negara pendiri", 'r'),
             ("Sekjen membantu, bukan memutuskan", 'n')], res="Konsultasi & konsensus"),
 dict(cat="Hukum Laut",
      q="Kapal ikan asing tertangkap menangkap ikan tanpa izin pada jarak 150 mil laut dari garis pangkal kepulauan Indonesia. "
        "Status wilayah dan hak Indonesia adalah ...",
      n_soal="Kapal ikan asing tertangkap menangkap ikan tanpa izin, pada jarak seratus lima puluh mil laut dari garis pangkal kepulauan Indonesia. "
             "Bagaimana status wilayah dan hak Indonesia?",
      opts=["Laut teritorial, kedaulatan penuh", "Laut lepas, Indonesia tidak berwenang", "Zona tambahan, hanya urusan bea cukai",
            "ZEE, Indonesia punya hak berdaulat atas ikan di sana", "Landas kontinen, hanya untuk tambang"],
      ans=3, trik="12 » 24 » 200 mil",
      steps=[("UNCLOS 1982: laut teritorial 12 mil", 'n'), ("Zona tambahan 24 mil", 'n'),
             ("ZEE sampai 200 mil » 150 mil di dalamnya", 'k'), ("Di ZEE: hak berdaulat atas sumber daya alam", 'n'),
             ("Jebakan: bukan laut lepas, bukan kedaulatan penuh", 'r')], res="ZEE, hak berdaulat"),
 dict(cat="Hitungan Zona Waktu",
      q="Rapat virtual antara Kemenlu di Jakarta (UTC+7) dan PTRI Jenewa (UTC+1) dijadwalkan pukul 15.00 waktu Jenewa. "
        "Rapat itu dimulai pukul ... WIB",
      n_soal="Rapat virtual antara Kemenlu di Jakarta, U T C plus tujuh, dan P T R I Jenewa, U T C plus satu, dijadwalkan pukul lima belas waktu Jenewa. "
             "Rapat itu dimulai pukul berapa W I B?",
      opts=["09.00 WIB", "15.00 WIB", "16.00 WIB", "21.00 WIB", "22.00 WIB"],
      ans=3, trik="Ke timur maju, ke barat mundur",
      steps=[("Selisih: (+7) - (+1) = 6 jam", 'k'), ("Jakarta lebih timur » jamnya lebih maju", 'n'),
             ("15.00 + 6 jam = 21.00 WIB", 'n'), ("Jebakan: 15.00 - 6 = 09.00 (arah terbalik)", 'r'),
             ("Jawaban: 21.00 WIB", 'n')], res="21.00 WIB"),
 dict(cat="Negosiasi",
      q="Dalam perundingan, delegasi mitra meminta Anda menyetujui klausul baru yang berada di luar mandat delegasi Indonesia. "
        "Sikap Anda yang paling tepat ...",
      n_soal="Dalam perundingan, delegasi mitra meminta Anda menyetujui klausul baru yang berada di luar mandat delegasi Indonesia. "
             "Sikap Anda yang paling tepat adalah?",
      opts=["Langsung menyetujui agar perundingan cepat selesai", "Menolak dan meninggalkan ruang perundingan",
            "Menerima ad referendum: konsultasikan dulu ke Jakarta", "Diam saja dan berharap klausul itu terlupa",
            "Menyetujui lalu membatalkannya diam-diam nanti"],
      ans=2, scores=[1, 2, 5, 1, 1], trik="Di luar mandat? Konsultasi ke ibu kota",
      steps=[("Delegasi terikat mandat dari pemerintah", 'k'), ("Setuju langsung » melampaui kewenangan", 'r'),
             ("Walk out » merusak hubungan & perundingan", 'r'), ("Ad referendum = tunggu konfirmasi ibu kota", 'n'),
             ("Jaga perundingan tetap jalan, mandat aman", 'n')], res="Ad referendum"),
 dict(cat="Bahasa Inggris Diplomatik",
      q="\"After twelve hours of talks, the negotiations reached an IMPASSE.\" The word IMPASSE is closest in meaning to ...",
      n_soal="After twelve hours of talks, the negotiations reached an impasse. The word impasse is closest in meaning to?",
      opts=["Deadlock", "Agreement", "Breakthrough", "Compromise", "Celebration"],
      ans=0, trik="Impasse = jalan buntu",
      steps=[("Impasse = situasi tanpa kemajuan", 'k'), ("Sinonim: deadlock, stalemate", 'n'),
             ("Breakthrough » terobosan (kebalikannya)", 'r'), ("Agreement/compromise » sudah ada kesepakatan", 'r'),
             ("Jawaban: Deadlock", 'n')], res="Deadlock"),
 dict(cat="Diplomasi Publik",
      q="Berita bohong tentang Indonesia viral di media negara tempat Anda bertugas dan mulai memengaruhi minat wisatawan. Langkah paling tepat ...",
      n_soal="Berita bohong tentang Indonesia viral di media negara tempat Anda bertugas, dan mulai memengaruhi minat wisatawan. Langkah yang paling tepat adalah?",
      opts=["Membiarkan karena nanti mereda sendiri", "Klarifikasi cepat berbasis data lewat kanal resmi, koordinasi pusat",
            "Membalas dengan menyerang media tersebut", "Meminta pemerintah setempat menutup media itu",
            "Menyebarkan berita tandingan tanpa sumber"],
      ans=1, scores=[1, 5, 1, 2, 1], trik="Cepat, berbasis data, lewat kanal resmi",
      steps=[("Citra negara = bagian kepentingan nasional", 'k'), ("Dibiarkan » persepsi salah makin meluas", 'r'),
             ("Menyerang/menutup media » krisis baru", 'r'), ("Klarifikasi data + kanal resmi + koordinasi", 'n'),
             ("Libatkan media & mitra setempat", 'n')], res="Klarifikasi berbasis data"),
    ])

# 10 Des 2026 - Short: Analis Perkara Peradilan (Calon Hakim) Peradilan TUN
F['app_hakim_tun_short_20261210'] = dict(
    platform='short', formasi="Analis Perkara Peradilan (Calon Hakim) Peradilan TUN", singkat="APP Calon Hakim TUN",
    info=dict(pendidikan="S-1 Hukum / S-1 Ilmu Hukum",
              instansi="Pengadilan Tata Usaha Negara - Mahkamah Agung RI",
              tugas=["Menganalisis & menelaah berkas perkara TUN", "Mendukung administrasi & manajemen perkara",
                     "Mengikuti pendidikan calon hakim"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Analis Perkara Peradilan, calon hakim Peradilan Tata Usaha Negara, di Mahkamah Agung. "
           "Formasi ini untuk lulusan S1 hukum atau ilmu hukum, dan ditempatkan di Pengadilan Tata Usaha Negara. "
           "Tugasnya menganalisis berkas perkara, mendukung manajemen perkara, lalu mengikuti pendidikan calon hakim. Yuk, langsung ke soalnya!",
    n_tutup="Mau latihan ratusan soal C P N S formasi Analis Perkara Peradilan calon hakim T U N lengkap dengan pembahasan terbaru? Dapatkan di fungsional titik id. Follow untuk soal formasi lainnya!",
    soals=[dict(cat="Hukum Acara PTUN",
        q="Rudi, PNS, menerima SK pemberhentian pada 2 Januari 2026. Ia menempuh keberatan lalu banding administratif. "
          "Keputusan banding ditandatangani 20 Februari 2026 dan diterima Rudi 3 Maret 2026. "
          "Tenggang waktu 90 hari untuk menggugat ke PTUN dihitung sejak ...",
        n_soal="Rudi, seorang P N S, menerima S K pemberhentian pada dua Januari dua ribu dua puluh enam. Ia menempuh keberatan, lalu banding administratif. "
               "Keputusan banding ditandatangani dua puluh Februari, dan diterima Rudi tiga Maret dua ribu dua puluh enam. "
               "Tenggang waktu sembilan puluh hari untuk menggugat ke P T U N dihitung sejak kapan?",
        opts=["2 Januari 2026, saat SK pemberhentian diterima", "Tanggal Rudi mengajukan keberatan",
              "20 Februari 2026, saat keputusan banding diteken", "3 Maret 2026, saat keputusan banding diterima",
              "Tidak berlaku, gugatan langsung ke PT TUN"],
        ans=3, trik="Hitung dari hasil upaya administratif DITERIMA",
        steps=[("Sudah tempuh upaya administratif » pakai Perma 6/2018", 'k'),
               ("Pasal 5: 90 hari sejak keputusan upaya adm. diterima", 'n'),
               ("Jebakan: hitung dari SK awal 2 Januari", 'r'),
               ("Jebakan: tanggal diteken, bukan diterima", 'r'),
               ("Diterima Rudi 3 Maret 2026 » mulai dihitung", 'n')],
        res="Sejak 3 Maret 2026")],
    yt="Soal CPNS Calon Hakim PTUN 2026-2027: Tenggang Gugatan 90 Hari Dihitung Sejak Kapan? #Shorts",
    cap="", tags="#soalcpns #calonhakim #analisperkaraperadilan #ptun #cpnsma #cpns2026 #formasicpns #fungsionalid",
)

# 10 Des 2026 - Short: Analis Pengembangan Kompetensi ASN Ahli Pertama
F['analis_bangkom_short_20261210'] = dict(
    platform='short', formasi="Analis Pengembangan Kompetensi ASN Ahli Pertama", singkat="Analis Bangkom ASN",
    info=dict(pendidikan="S1/D4 sesuai formasi (mis. psikologi, manajemen, administrasi)",
              instansi="Instansi pusat & daerah (unit SDM/BPSDM) - pembina: LAN",
              tugas=["Menganalisis kebutuhan pengembangan kompetensi", "Merencanakan & merancang program pelatihan",
                     "Memantau & mengevaluasi hasil pelatihan ASN"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Analis Pengembangan Kompetensi A S N Ahli Pertama. "
           "Formasi ini untuk lulusan S1 sesuai kualifikasi instansi, seperti psikologi, manajemen, atau administrasi, dan ditempatkan di unit S D M instansi pusat maupun daerah, dengan Lembaga Administrasi Negara sebagai instansi pembina. "
           "Tugasnya menganalisis kebutuhan pengembangan kompetensi, merancang program pelatihan, serta mengevaluasi hasilnya. Yuk, langsung ke soalnya!",
    n_tutup="Mau latihan ratusan soal C P N S formasi Analis Pengembangan Kompetensi A S N lengkap dengan pembahasan terbaru? Dapatkan di fungsional titik id. Follow untuk soal formasi lainnya!",
    soals=[dict(cat="Evaluasi Pelatihan",
        q="Usai pelatihan layanan prima, rata-rata nilai post-test peserta naik dari 60 menjadi 85. Tiga bulan kemudian, "
          "Rina (Analis Bangkom) meminta atasan langsung menilai apakah peserta sudah menerapkan teknik layanan prima di unit kerjanya. "
          "Menurut model Kirkpatrick, evaluasi yang dilakukan Rina berada pada level ...",
        n_soal="Usai pelatihan layanan prima, rata-rata nilai post test peserta naik dari enam puluh menjadi delapan puluh lima. Tiga bulan kemudian, "
               "Rina, seorang Analis Bangkom, meminta atasan langsung menilai apakah peserta sudah menerapkan teknik layanan prima di unit kerjanya. "
               "Menurut model Kirkpatrick, evaluasi yang dilakukan Rina berada pada level berapa?",
        opts=["Level 1 - Reaksi (Reaction)", "Level 2 - Pembelajaran (Learning)", "Level 3 - Perilaku (Behavior)",
              "Level 4 - Hasil (Results)", "Level 5 - Return on Investment"],
        ans=2, trik="Diterapkan di tempat kerja = Perilaku",
        steps=[("Kunci: menilai PENERAPAN di tempat kerja", 'k'),
               ("Post-test 60 » 85 = Level 2 (Pembelajaran)", 'r'),
               ("Level 1 Reaksi » kepuasan peserta saja", 'n'),
               ("Level 4 Hasil » dampak ke kinerja organisasi", 'r'),
               ("Atasan menilai penerapan » Level 3 Perilaku", 'n')],
        res="Level 3 - Perilaku")],
    yt="Soal CPNS Analis Pengembangan Kompetensi ASN 2026-2027: Evaluasi Kirkpatrick Level Berapa? #Shorts",
    cap="", tags="#soalcpns #analispengembangankompetensi #analisbangkom #kirkpatrick #cpns2026 #formasicpns #fungsionalid",
)

# 10 Des 2026 - Short (sosmed, TANPA VO): Analis Perkara Peradilan (Calon Hakim) Peradilan TUN - seri 2
F['app_hakim_tun2_short_20261210'] = dict(
    platform='short', formasi="Analis Perkara Peradilan (Calon Hakim) Peradilan TUN", singkat="APP Calon Hakim TUN",
    info=dict(pendidikan="S-1 Hukum / S-1 Ilmu Hukum",
              instansi="Pengadilan Tata Usaha Negara - Mahkamah Agung RI",
              tugas=["Menganalisis & menelaah berkas perkara TUN", "Mendukung administrasi & manajemen perkara",
                     "Mengikuti pendidikan calon hakim"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Analis Perkara Peradilan, calon hakim Peradilan Tata Usaha Negara, di Mahkamah Agung. "
           "Formasi ini untuk lulusan S1 hukum atau ilmu hukum, dan ditempatkan di Pengadilan Tata Usaha Negara. "
           "Tugasnya menganalisis berkas perkara, mendukung manajemen perkara, lalu mengikuti pendidikan calon hakim. Yuk, langsung ke soalnya!",
    n_tutup="Mau latihan ratusan soal C P N S formasi Analis Perkara Peradilan calon hakim T U N lengkap dengan pembahasan terbaru? Dapatkan di fungsional titik id. Follow untuk soal formasi lainnya!",
    soals=[dict(cat="Objek Sengketa TUN",
        q="Darto keberatan atas lima tindakan pejabat berikut dan ingin menggugatnya ke PTUN. "
          "Berdasarkan Pasal 2 UU 9/2004, manakah yang DAPAT menjadi objek sengketa tata usaha negara?",
        opts=["Surat kades soal jual beli tanah kas desa", "Peraturan Bupati tentang tarif retribusi pasar",
              "SK Bupati mencabut izin usaha toko Darto", "Keputusan KPU kabupaten soal hasil pemilu",
              "Penetapan penahanan Darto oleh jaksa (KUHAP)"],
        ans=2, trik="Coret dulu 7 pengecualian Pasal 2",
        steps=[("Kunci: KTUN konkret, individual, final", 'k'),
               ("Jual beli tanah kas desa » perbuatan perdata", 'r'),
               ("Perbup tarif retribusi » pengaturan umum", 'r'),
               ("Penahanan jaksa & hasil pemilu » dikecualikan", 'r'),
               ("Cabut izin toko Darto » KTUN, bisa digugat", 'n')],
        res="SK pencabutan izin usaha",
        t_steps=[2.3, 10.6, 15.5, 21.4, 28.8], t_ans=41.3)],   # VO pembahasan (rekaman TTS 13.06, dipotong)
    yt="Soal CPNS Calon Hakim PTUN 2026-2027: Mana yang Bisa Digugat ke PTUN? #Shorts",
    cap="", tags="#soalcpns #calonhakim #analisperkaraperadilan #ptun #cpnsma #cpns2026 #formasicpns #fungsionalid",
)

# 10 Des 2026 - YouTube: Soal CPNS Kemenlu (lintas jabatan, non-duplikat dgn video Diplomat 9 Des)
F['kemenlu_yt_20261210'] = dict(
    platform='yt', formasi="Kementerian Luar Negeri (Kemenlu)", singkat="Kemenlu",
    info=dict(pendidikan="D-III s.d. S-1/profesi sesuai jabatan yang dilamar",
              instansi="Kemenlu RI - unit organisasi di lingkungan kementerian",
              tugas=["Diplomasi & pelindungan WNI", "Kanselerai: keuangan & administrasi perwakilan",
                     "Informasi & komunikasi diplomatik", "Audit, pengolahan data & dukungan manajemen"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S Kementerian Luar Negeri. "
           "Tahun ini Kemenlu membuka dua ratus delapan puluh lima formasi untuk empat belas jabatan, mulai lulusan D3 sampai S1 dan profesi, "
           "dengan pendaftaran sampai dua puluh satu Desember dua ribu dua puluh enam. "
           "Jabatannya antara lain Diplomat, Penata Kanselerai, Pranata Informasi Diplomatik, Auditor, dan Pengolah Data dan Informasi. "
           "Ada sebelas soal lintas jabatan yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S Kementerian Luar Negeri, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Dasar Hukum Hubungan Luar Negeri",
      q="Undang-undang yang menjadi dasar penyelenggaraan hubungan luar negeri dan pelaksanaan politik luar negeri Indonesia adalah ...",
      n_soal="Undang-undang yang menjadi dasar penyelenggaraan hubungan luar negeri dan pelaksanaan politik luar negeri Indonesia adalah?",
      opts=["UU Nomor 24 Tahun 2000", "UU Nomor 6 Tahun 2011", "UU Nomor 37 Tahun 1999", "UU Nomor 12 Tahun 2006", "UU Nomor 5 Tahun 2014"],
      ans=2, trik="37/1999 = hubungan luar negeri",
      steps=[("UU 37/1999 » Hubungan Luar Negeri", 'k'), ("UU 24/2000 » Perjanjian Internasional", 'r'),
             ("UU 6/2011 » Keimigrasian", 'r'), ("UU 12/2006 » Kewarganegaraan", 'n'),
             ("UU 5/2014 » Aparatur Sipil Negara (lama)", 'n')], res="UU 37/1999"),
 dict(cat="Perjanjian Internasional",
      q="Indonesia menandatangani perjanjian penetapan batas laut dengan negara tetangga. Menurut UU Perjanjian Internasional, "
        "pengesahan perjanjian ini dilakukan dengan ...",
      n_soal="Indonesia menandatangani perjanjian penetapan batas laut dengan negara tetangga. Menurut Undang-Undang Perjanjian Internasional, "
             "pengesahan perjanjian ini dilakukan dengan apa?",
      opts=["Peraturan Menteri Luar Negeri", "Undang-undang", "Keputusan Dirjen", "Cukup ditandatangani Duta Besar", "Peraturan Daerah"],
      ans=1, trik="Batas wilayah & kedaulatan = undang-undang",
      steps=[("Kata kunci: BATAS wilayah negara", 'k'), ("Materi tertentu wajib disahkan dengan UU", 'n'),
             ("Termasuk perubahan wilayah/penetapan batas", 'n'), ("Materi teknis lain » cukup Peraturan Presiden", 'n'),
             ("Jebakan: cukup tanda tangan Dubes", 'r')], res="Undang-undang"),
 dict(cat="Kanselerai - Kurs",
      q="Sebuah perwakilan RI menerima pagu belanja operasional USD 12.500. Jika kurs yang ditetapkan Rp16.400 per USD, nilai pagu "
        "dalam rupiah adalah ...",
      n_soal="Sebuah perwakilan R I menerima pagu belanja operasional dua belas ribu lima ratus dolar Amerika. Jika kurs yang ditetapkan "
             "enam belas ribu empat ratus rupiah per dolar, berapa nilai pagu dalam rupiah?",
      opts=["Rp205.000.000", "Rp20.500.000", "Rp196.800.000", "Rp2.050.000.000", "Rp164.000.000"],
      ans=0, trik="12,5 ribu x 16,4 ribu",
      steps=[("Nilai = 12.500 x 16.400", 'k'), ("12.500 x 16.000 = 200.000.000", 'n'),
             ("12.500 x 400 = 5.000.000", 'n'), ("Total = Rp205.000.000", 'n'),
             ("Jebakan: salah jumlah nol » Rp20,5 juta", 'r')], res="Rp205.000.000"),
 dict(cat="Pengamanan Informasi",
      q="Dalam pengelolaan dokumen diplomatik, urutan klasifikasi keamanan informasi dari yang PALING TINGGI adalah ...",
      n_soal="Dalam pengelolaan dokumen diplomatik, klasifikasi keamanan informasi yang paling tinggi adalah?",
      opts=["Rahasia", "Terbatas", "Biasa", "Sangat Rahasia", "Penting"],
      ans=3, trik="Sangat Rahasia > Rahasia > Terbatas > Biasa",
      steps=[("Urutan: Sangat Rahasia » tertinggi", 'k'), ("Lalu Rahasia, kemudian Terbatas", 'n'),
             ("Biasa/terbuka » terendah", 'n'), ("Jebakan: Rahasia dianggap tertinggi", 'r'),
             ("'Penting' » sifat urgensi, bukan klasifikasi", 'r')], res="Sangat Rahasia"),
 dict(cat="Pelayanan Kekonsuleran",
      q="Paspor seorang WNI yang sedang berwisata hilang di luar negeri, padahal ia harus pulang ke Indonesia dua hari lagi. "
        "Dokumen yang tepat diterbitkan perwakilan RI adalah ...",
      n_soal="Paspor seorang W N I yang sedang berwisata hilang di luar negeri, padahal ia harus pulang ke Indonesia dua hari lagi. "
             "Dokumen apa yang tepat diterbitkan perwakilan R I?",
      opts=["Visa diplomatik", "Kartu izin tinggal", "Surat keterangan domisili", "Paspor dinas",
            "Surat Perjalanan Laksana Paspor (SPLP)"],
      ans=4, trik="Paspor hilang + harus pulang = SPLP",
      steps=[("Kata kunci: paspor hilang, mendesak pulang", 'k'), ("SPLP » dokumen perjalanan pengganti paspor", 'n'),
             ("Diterbitkan perwakilan RI", 'n'), ("Visa & izin tinggal » dari negara setempat", 'r'),
             ("Paspor dinas » untuk tugas pemerintah", 'r')], res="SPLP"),
 dict(cat="Kewarganegaraan Ganda Terbatas",
      q="Rina lahir dari ayah WNI dan ibu warga negara Jepang sehingga berkewarganegaraan ganda terbatas. Menurut UU Kewarganegaraan, "
        "ia wajib memilih salah satu kewarganegaraan paling lambat pada usia ...",
      n_soal="Rina lahir dari ayah W N I dan ibu warga negara Jepang, sehingga berkewarganegaraan ganda terbatas. Menurut Undang-Undang Kewarganegaraan, "
             "ia wajib memilih salah satu kewarganegaraan paling lambat pada usia berapa?",
      opts=["17 tahun", "18 tahun", "21 tahun", "25 tahun", "Bebas, tidak wajib memilih"],
      ans=2, trik="18 tahun + 3 tahun = 21",
      steps=[("Ganda terbatas sampai usia 18/menikah", 'k'), ("Lalu wajib memilih dalam 3 tahun", 'n'),
             ("18 + 3 = paling lambat usia 21", 'n'), ("Jebakan: 18 » itu batas ganda terbatas", 'r'),
             ("Indonesia tidak mengenal ganda bebas", 'r')], res="21 tahun"),
 dict(cat="Pelindungan WNI",
      q="Andi akan bekerja dan menetap dua tahun di Korea Selatan. Langkah yang dianjurkan agar perwakilan RI dapat memberikan "
        "pelindungan bila terjadi keadaan darurat adalah ...",
      n_soal="Andi akan bekerja dan menetap dua tahun di Korea Selatan. Langkah apa yang dianjurkan agar perwakilan R I dapat memberikan "
             "pelindungan bila terjadi keadaan darurat?",
      opts=["Melakukan lapor diri ke perwakilan RI, misalnya lewat portal Peduli WNI", "Mengganti paspor menjadi paspor dinas",
            "Mengajukan kewarganegaraan Korea", "Tidak perlu apa-apa, data otomatis terkirim", "Cukup lapor ke RT di Indonesia"],
      ans=0, trik="Menetap di luar negeri = lapor diri",
      steps=[("Kata kunci: menetap lama di luar negeri", 'k'), ("Lapor diri » data WNI tercatat di perwakilan", 'n'),
             ("Memudahkan evakuasi & pelindungan darurat", 'n'), ("Jebakan: data otomatis terkirim", 'r'),
             ("Paspor dinas » bukan untuk pekerja", 'r')], res="Lapor diri"),
 dict(cat="Korespondensi Diplomatik",
      q="Surat resmi antarperwakilan atau kementerian luar negeri yang ditulis dengan sudut pandang orang ketiga, tidak ditandatangani, "
        "dan cukup diberi paraf serta cap disebut ...",
      n_soal="Surat resmi antarperwakilan atau kementerian luar negeri yang ditulis dengan sudut pandang orang ketiga, tidak ditandatangani, "
             "dan cukup diberi paraf serta cap disebut apa?",
      opts=["Surat kepercayaan", "Nota verbal", "Memorandum of Understanding", "Aide-memoire", "Surat kuasa penuh"],
      ans=1, trik="Orang ketiga + paraf = nota verbal",
      steps=[("Ciri: orang ketiga, tanpa tanda tangan", 'k'), ("Itulah nota verbal (note verbale)", 'n'),
             ("Surat kepercayaan » bukti penugasan Dubes", 'r'), ("Surat kuasa penuh » untuk perundingan", 'r'),
             ("MoU » bentuk perjanjian", 'n')], res="Nota verbal"),
 dict(cat="Pengolahan Data",
      q="Jumlah WNI yang melakukan lapor diri di sebuah KBRI naik dari 2.400 orang tahun lalu menjadi 3.000 orang tahun ini. "
        "Persentase kenaikannya adalah ...",
      n_soal="Jumlah W N I yang melakukan lapor diri di sebuah K B R I naik dari dua ribu empat ratus orang tahun lalu menjadi tiga ribu orang tahun ini. "
             "Berapa persentase kenaikannya?",
      opts=["20%", "60%", "80%", "25%", "125%"],
      ans=3, trik="Kenaikan dibagi data AWAL",
      steps=[("Selisih = 3.000 - 2.400 = 600", 'n'), ("Bagi dengan data awal: 600 : 2.400", 'k'),
             ("= 0,25 = 25%", 'n'), ("Jebakan: 600 : 3.000 = 20%", 'r'),
             ("125% » perbandingan, bukan kenaikan", 'r')], res="25%"),
 dict(cat="Audit Layanan",
      q="Standar waktu layanan legalisasi dokumen adalah 5 hari kerja. Sampel lima permohonan selesai dalam 4, 6, 5, 3, dan 7 hari kerja. "
        "Kesimpulan auditor yang tepat adalah ...",
      n_soal="Standar waktu layanan legalisasi dokumen adalah lima hari kerja. Sampel lima permohonan selesai dalam empat, enam, lima, tiga, dan tujuh hari kerja. "
             "Kesimpulan auditor yang tepat adalah?",
      opts=["Semua permohonan sudah sesuai standar", "Semua permohonan terlambat", "Rata-rata 6 hari, layanan tidak sesuai standar",
            "Rata-rata 4 hari, layanan sangat cepat", "Rata-rata sesuai standar, tetapi 2 dari 5 permohonan melebihi 5 hari"],
      ans=4, trik="Cek rata-rata DAN sebarannya",
      steps=[("Jumlah = 4+6+5+3+7 = 25", 'n'), ("Rata-rata = 25 : 5 = 5 hari", 'k'),
             ("Rata-rata sesuai standar", 'n'), ("Tapi 6 & 7 hari » 2 permohonan lewat", 'n'),
             ("Jebakan: rata-rata pas = semua sesuai", 'r')], res="Rata-rata sesuai, 2 lewat"),
 dict(cat="Integritas Pelayanan",
      q="Saat bertugas di loket layanan kekonsuleran, seorang pemohon menyelipkan uang dan meminta paspornya diselesaikan hari itu juga, "
        "mendahului pemohon lain. Sikap Anda ...",
      n_soal="Saat bertugas di loket layanan kekonsuleran, seorang pemohon menyelipkan uang dan meminta paspornya diselesaikan hari itu juga, "
             "mendahului pemohon lain. Bagaimana sikap Anda?",
      opts=["Menerima karena ia sedang terburu-buru", "Menolak uangnya, tetapi tetap mendahulukan berkasnya",
            "Menolak dengan sopan, menjelaskan prosedur dan waktu layanan, serta melaporkan upaya tersebut", "Menerima lalu menyerahkannya ke kas kantor",
            "Memarahinya di depan pemohon lain"],
      ans=2, scores=[1, 3, 5, 2, 2], trik="Tolak, jelaskan prosedur, laporkan",
      steps=[("Uang untuk mempercepat = suap/gratifikasi", 'k'), ("Mendahulukan » tidak adil bagi pemohon lain", 'r'),
             ("Diserahkan ke kas » tetap menerima suap", 'r'), ("Tolak sopan & jelaskan prosedur layanan", 'n'),
             ("Laporkan sesuai mekanisme pengaduan", 'n')], res="Tolak, jelaskan, laporkan"),
    ])

# 10 Des 2026 - YouTube: Analis Pengembangan Kompetensi ASN Ahli Pertama
F['akp_yt_20261210'] = dict(
    platform='yt', formasi="Analis Pengembangan Kompetensi ASN Ahli Pertama", singkat="Analis Kompetensi ASN",
    info=dict(pendidikan="S1/D4 sesuai kualifikasi formasi instansi (rumpun manajemen)",
              instansi="Unit SDM/kepegawaian & lembaga pelatihan di instansi pusat dan daerah",
              tugas=["Merencanakan kebutuhan pengembangan kompetensi (TNA)", "Merancang program pengembangan kompetensi",
                     "Mengendalikan & mengevaluasi program", "Menjaga hak pengembangan kompetensi ASN"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Analis Pengembangan Kompetensi A S N Ahli Pertama. "
           "Jabatan ini termasuk rumpun manajemen, dan ditempatkan di unit S D M atau lembaga pelatihan, baik di instansi pusat maupun daerah. "
           "Tugasnya merencanakan kebutuhan pengembangan kompetensi, merancang programnya, lalu mengendalikan dan mengevaluasi program tersebut. "
           "Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Analis Pengembangan Kompetensi, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Lingkup Tugas",
      q="Seorang Analis Pengembangan Kompetensi membandingkan standar kompetensi jabatan dengan hasil penilaian kompetensi pegawai. "
        "Kegiatan ini termasuk tahap ...",
      n_soal="Seorang Analis Pengembangan Kompetensi membandingkan standar kompetensi jabatan dengan hasil penilaian kompetensi pegawai. "
             "Kegiatan ini termasuk tahap apa?",
      opts=["Pelaksanaan pelatihan", "Perencanaan kebutuhan pengembangan kompetensi", "Evaluasi pascapelatihan",
            "Pengadaan sarana pelatihan", "Penyusunan laporan keuangan diklat"],
      ans=1, trik="Bandingkan standar vs aktual = analisis kebutuhan",
      steps=[("3 lingkup: perencanaan, perancangan, evaluasi", 'k'), ("Bandingkan standar vs aktual = cari gap", 'n'),
             ("Analisis gap = Training Need Analysis", 'k'), ("Jebakan: evaluasi » dilakukan SETELAH program", 'r'),
             ("Jawaban: perencanaan kebutuhan", 'n')], res="Perencanaan kebutuhan"),
 dict(cat="Hak 20 JP",
      q="Setiap PNS berhak atas pengembangan kompetensi paling sedikit 20 JP per tahun. Hingga Oktober, seorang pegawai baru mengikuti "
        "webinar 4 JP dan e-learning 8 JP. Kekurangan JP yang masih harus dipenuhi adalah ...",
      n_soal="Setiap P N S berhak atas pengembangan kompetensi paling sedikit dua puluh jam pelajaran per tahun. Hingga Oktober, seorang pegawai baru mengikuti "
             "webinar empat jam pelajaran dan e-learning delapan jam pelajaran. Berapa kekurangan jam pelajaran yang masih harus dipenuhi?",
      opts=["4 JP", "6 JP", "8 JP", "12 JP", "16 JP"],
      ans=2, trik="Target - (jumlah semua JP)",
      steps=[("Hak minimal: 20 JP per tahun", 'k'), ("Sudah: 4 JP + 8 JP = 12 JP", 'n'),
             ("Kurang: 20 - 12 = 8 JP", 'n'), ("Jebakan: 20 - 4 = 16 (lupa e-learning)", 'r'),
             ("Jebakan: 12 JP itu yang SUDAH, bukan kurang", 'r')], res="8 JP"),
 dict(cat="Model 70-20-10",
      q="Seorang pegawai ditugaskan memimpin proyek lintas unit agar kemampuan koordinasinya meningkat. Dalam model 70-20-10, "
        "cara belajar ini termasuk porsi ...",
      n_soal="Seorang pegawai ditugaskan memimpin proyek lintas unit agar kemampuan koordinasinya meningkat. Dalam model tujuh puluh, dua puluh, sepuluh, "
             "cara belajar ini termasuk porsi berapa?",
      opts=["70% - belajar dari pengalaman kerja", "20% - belajar dari interaksi sosial", "10% - pelatihan formal klasikal",
            "Di luar model 70-20-10", "100% - pelatihan formal"],
      ans=0, trik="Belajar sambil bekerja = 70",
      steps=[("70: pengalaman & penugasan kerja", 'k'), ("20: coaching, mentoring, interaksi", 'n'),
             ("10: pelatihan formal/klasikal", 'n'), ("Memimpin proyek = belajar dari pekerjaan", 'n'),
             ("Jebakan: 20% » itu belajar dari orang lain", 'r')], res="70% pengalaman kerja"),
 dict(cat="Kirkpatrick",
      q="Di akhir pelatihan, panitia membagikan angket tentang kepuasan peserta terhadap materi, pengajar, dan fasilitas. "
        "Menurut model Kirkpatrick, evaluasi ini berada pada level ...",
      n_soal="Di akhir pelatihan, panitia membagikan angket tentang kepuasan peserta terhadap materi, pengajar, dan fasilitas. "
             "Menurut model Kirkpatrick, evaluasi ini berada pada level berapa?",
      opts=["Level 4 - Hasil", "Level 3 - Perilaku", "Level 2 - Pembelajaran", "Level 5 - ROI", "Level 1 - Reaksi"],
      ans=4, trik="Puas/tidak puas = Reaksi",
      steps=[("L1 Reaksi: kepuasan peserta", 'k'), ("L2 Pembelajaran: pre-test/post-test", 'n'),
             ("L3 Perilaku: penerapan di tempat kerja", 'n'), ("L4 Hasil: dampak bagi organisasi", 'n'),
             ("Jebakan: angket ≠ ujian pengetahuan (L2)", 'r')], res="Level 1 - Reaksi"),
 dict(cat="Analisis Gap",
      q="Standar vs nilai aktual pegawai: Integritas 4 vs 4, Komunikasi 3 vs 2, Analisis Data 4 vs 1, Kerja Sama 3 vs 2, "
        "Pelayanan Publik 4 vs 3. Kompetensi yang paling diprioritaskan untuk dikembangkan adalah ...",
      n_soal="Standar dibanding nilai aktual pegawai: Integritas empat banding empat. Komunikasi tiga banding dua. Analisis Data empat banding satu. "
             "Kerja Sama tiga banding dua. Pelayanan Publik empat banding tiga. Kompetensi yang paling diprioritaskan untuk dikembangkan adalah?",
      opts=["Integritas", "Komunikasi", "Kerja Sama", "Analisis Data", "Pelayanan Publik"],
      ans=3, trik="Prioritas = gap terbesar",
      steps=[("Gap = standar - aktual", 'k'), ("Integritas 0 · Komunikasi 1 · Kerja Sama 1", 'n'),
             ("Pelayanan Publik 1 · Analisis Data 3", 'n'), ("Gap terbesar: Analisis Data (3)", 'k'),
             ("Jebakan: pilih standar tertinggi saja", 'r')], res="Analisis Data"),
 dict(cat="Mentoring",
      q="Pegawai baru dibimbing oleh pegawai senior yang membagikan pengalaman, nasihat karier, dan cara kerja di instansi. "
        "Metode pengembangan ini disebut ...",
      n_soal="Pegawai baru dibimbing oleh pegawai senior yang membagikan pengalaman, nasihat karier, dan cara kerja di instansi. "
             "Metode pengembangan ini disebut apa?",
      opts=["Coaching", "Mentoring", "Benchmarking", "Job rotation", "E-learning"],
      ans=1, trik="Mentor berbagi, coach bertanya",
      steps=[("Kata kunci: senior BERBAGI pengalaman", 'k'), ("Mentoring = transfer pengalaman dari senior", 'n'),
             ("Jebakan: coaching » menggali potensi lewat pertanyaan", 'r'), ("Benchmarking » belajar ke organisasi lain", 'n'),
             ("Jawaban: Mentoring", 'n')], res="Mentoring"),
 dict(cat="Model ADDIE",
      q="Tim telah menetapkan tujuan pembelajaran dan struktur kurikulum pelatihan. Menurut model ADDIE, tahap berikutnya adalah ...",
      n_soal="Tim telah menetapkan tujuan pembelajaran dan struktur kurikulum pelatihan. Menurut model ADDIE, tahap berikutnya adalah?",
      opts=["Analysis", "Evaluation", "Implementation", "Design", "Development"],
      ans=4, trik="A-D-D-I-E, berurutan",
      steps=[("ADDIE: Analysis » Design » Development", 'k'), ("» Implementation » Evaluation", 'n'),
             ("Tujuan & kurikulum = tahap Design", 'n'), ("Berikutnya: Development (bahan ajar, media)", 'n'),
             ("Jebakan: Design » sedang/sudah dilakukan", 'r')], res="Development"),
 dict(cat="Efisiensi Biaya",
      q="Pelatihan klasikal untuk 30 peserta menelan biaya Rp45.000.000. Versi e-learning untuk 120 peserta menelan biaya Rp60.000.000. "
        "Selisih biaya per peserta adalah ...",
      n_soal="Pelatihan klasikal untuk tiga puluh peserta menelan biaya empat puluh lima juta rupiah. Versi e-learning untuk seratus dua puluh peserta "
             "menelan biaya enam puluh juta rupiah. Berapa selisih biaya per peserta?",
      opts=["Rp250.000", "Rp500.000", "Rp1.000.000", "Rp1.500.000", "Rp15.000.000"],
      ans=2, trik="Bandingkan per peserta, bukan total",
      steps=[("Klasikal: 45 jt : 30 = Rp1.500.000", 'n'), ("E-learning: 60 jt : 120 = Rp500.000", 'n'),
             ("Selisih: 1.500.000 - 500.000", 'k'), ("= Rp1.000.000 per peserta", 'n'),
             ("Jebakan: 60 - 45 = 15 jt (selisih total)", 'r')], res="Rp1.000.000"),
 dict(cat="Transfer Belajar",
      q="Evaluasi menunjukkan alumni pelatihan tidak menerapkan materi di kantor karena atasan tidak memberi kesempatan. "
        "Rekomendasi Anda yang paling tepat ...",
      n_soal="Evaluasi menunjukkan alumni pelatihan tidak menerapkan materi di kantor, karena atasan tidak memberi kesempatan. "
             "Rekomendasi Anda yang paling tepat adalah?",
      opts=["Mengulang pelatihan yang sama tahun depan", "Menambah durasi pelatihan dua kali lipat",
            "Libatkan atasan: rencana aksi pascapelatihan & pemantauannya", "Menghentikan program pelatihan tersebut",
            "Memberi sanksi kepada alumni pelatihan"],
      ans=2, scores=[2, 1, 5, 2, 1], trik="Masalah di lingkungan kerja, bukan di kelas",
      steps=[("Akar masalah: dukungan atasan rendah", 'k'), ("Ulang/tambah durasi » tidak menyentuh akar", 'r'),
             ("Sanksi alumni » salah sasaran", 'r'), ("Libatkan atasan sejak awal", 'n'),
             ("Rencana aksi + pemantauan pascapelatihan", 'n')], res="Libatkan atasan"),
 dict(cat="Jenis Kompetensi",
      q="Kemampuan seorang pegawai untuk bekerja sama dan berinteraksi dengan masyarakat yang beragam latar belakang agama, suku, "
        "dan budayanya termasuk kompetensi ...",
      n_soal="Kemampuan seorang pegawai untuk bekerja sama dan berinteraksi dengan masyarakat yang beragam latar belakang agama, suku, "
             "dan budayanya termasuk kompetensi apa?",
      opts=["Teknis", "Manajerial", "Pemerintahan", "Sosial kultural", "Fungsional"],
      ans=3, trik="Keberagaman = sosial kultural",
      steps=[("Kompetensi ASN: teknis, manajerial, sosial kultural", 'k'), ("Teknis » sesuai bidang tugas jabatan", 'n'),
             ("Manajerial » memimpin & mengelola unit", 'r'), ("Keberagaman masyarakat » sosial kultural", 'n'),
             ("Jawaban: Sosial kultural", 'n')], res="Sosial kultural"),
 dict(cat="Integritas",
      q="Kepala unit meminta Anda memasukkan studi banding ke luar negeri ke rencana pengembangan, padahal hasil analisis kebutuhan "
        "tidak menunjukkan kebutuhan itu. Sikap Anda ...",
      n_soal="Kepala unit meminta Anda memasukkan studi banding ke luar negeri ke rencana pengembangan, padahal hasil analisis kebutuhan "
             "tidak menunjukkan kebutuhan itu. Bagaimana sikap Anda?",
      opts=["Langsung memasukkan karena perintah atasan", "Menolak dan melaporkan ke inspektorat saat itu juga",
            "Menghapus diam-diam dari rencana", "Menyampaikan hasil TNA dan menawarkan alternatif yang relevan",
            "Meminta rekan lain yang mengerjakan"],
      ans=3, scores=[1, 2, 1, 5, 1], trik="Berbasis data, tetap santun ke atasan",
      steps=[("Rencana harus berbasis analisis kebutuhan", 'k'), ("Langsung masukkan » anggaran tidak tepat sasaran", 'r'),
             ("Lapor inspektorat dulu » melompati dialog", 'r'), ("Sampaikan data TNA secara santun", 'n'),
             ("Tawarkan alternatif yang sesuai kebutuhan", 'n')], res="Data TNA + alternatif"),
    ])

# 10 Des 2026 - YouTube: Analis Perkara Peradilan (Calon Hakim) Peradilan TUN
F['app_hakim_tun_yt_20261210'] = dict(
    platform='yt', formasi="Analis Perkara Peradilan (Calon Hakim) Peradilan Tata Usaha Negara", singkat="APP Calon Hakim TUN",
    info=dict(pendidikan="S-1 Hukum / S-1 Ilmu Hukum",
              instansi="Pengadilan Tata Usaha Negara - Mahkamah Agung RI",
              tugas=["Menganalisis & menelaah berkas perkara TUN", "Mendukung administrasi & manajemen perkara",
                     "Hukum acara PTUN & hukum administrasi negara", "Mengikuti pendidikan calon hakim"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Analis Perkara Peradilan, calon hakim Peradilan Tata Usaha Negara, di Mahkamah Agung. "
           "Formasi ini untuk lulusan S1 hukum atau ilmu hukum, dan ditempatkan di Pengadilan Tata Usaha Negara. "
           "Tugasnya menganalisis dan menelaah berkas perkara, mendukung manajemen perkara, lalu mengikuti pendidikan calon hakim. Materi yang wajib dikuasai: hukum acara PTUN dan hukum administrasi negara. "
           "Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Analis Perkara Peradilan calon hakim TUN, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Kompetensi Relatif",
      q="Budi yang berdomisili di Kota Lestari menggugat SK Bupati Sukamaju yang mencabut izin usahanya. Kantor Bupati Sukamaju "
        "berada di wilayah hukum PTUN Mandala. Menurut UU Peradilan TUN, gugatan diajukan ke ...",
      n_soal="Budi yang berdomisili di Kota Lestari menggugat S K Bupati Sukamaju yang mencabut izin usahanya. Kantor Bupati Sukamaju "
             "berada di wilayah hukum P T U N Mandala. Menurut Undang-Undang Peradilan T U N, gugatan diajukan ke mana?",
      opts=["PTUN di wilayah domisili Budi", "PTUN Mandala, tempat kedudukan tergugat", "PT TUN langsung sebagai tingkat pertama",
            "Pengadilan Negeri Sukamaju", "Mahkamah Agung"],
      ans=1, trik="Kompetensi relatif = kedudukan TERGUGAT",
      steps=[("Kompetensi relatif = PTUN mana yang berwenang", 'k'), ("Pasal 54: tempat kedudukan tergugat", 'n'),
             ("Tergugat = Bupati Sukamaju » PTUN Mandala", 'n'), ("Jebakan: domisili penggugat", 'r'),
             ("PN » sengketa perdata, bukan KTUN", 'r')], res="PTUN Mandala"),
 dict(cat="Para Pihak",
      q="Dalam sengketa tata usaha negara, susunan para pihak yang benar adalah ...",
      n_soal="Dalam sengketa tata usaha negara, susunan para pihak yang benar adalah?",
      opts=["Pejabat TUN dapat menggugat warga yang melanggar izin", "Penggugat orang/badan hukum perdata, tergugat Badan/Pejabat TUN",
            "Kedua pihak harus sama-sama Badan/Pejabat TUN", "Penggugat jaksa, tergugat warga negara",
            "Tergugat adalah atasan pejabat yang menerbitkan keputusan"],
      ans=1, trik="Tergugat TUN selalu pemerintah",
      steps=[("Sengketa TUN: warga vs Badan/Pejabat TUN", 'k'), ("Penggugat: orang atau badan hukum perdata", 'n'),
             ("Tergugat: pejabat yang menerbitkan KTUN", 'n'), ("Jebakan: pejabat menggugat warga", 'r'),
             ("Jebakan: atasan pejabat sebagai tergugat", 'r')], res="Warga vs Pejabat TUN"),
 dict(cat="Rapat Permusyawaratan",
      q="Ketua PTUN dalam rapat permusyawaratan menetapkan gugatan tidak diterima karena pokok gugatan nyata-nyata bukan wewenang "
        "pengadilan (dismissal). Upaya hukum penggugat terhadap penetapan itu adalah ...",
      n_soal="Ketua P T U N dalam rapat permusyawaratan menetapkan gugatan tidak diterima, karena pokok gugatan nyata-nyata bukan wewenang "
             "pengadilan. Upaya hukum penggugat terhadap penetapan dismissal itu adalah?",
      opts=["Banding ke PT TUN dalam 14 hari", "Kasasi ke Mahkamah Agung", "Perlawanan ke PTUN dalam 14 hari setelah diucapkan",
            "Peninjauan kembali", "Tidak ada upaya hukum apa pun"],
      ans=2, trik="Dismissal dilawan dengan PERLAWANAN",
      steps=[("Dismissal process: Pasal 62 UU PTUN", 'k'), ("Upaya hukumnya: perlawanan", 'n'),
             ("Diajukan dalam 14 hari setelah diucapkan", 'n'), ("Banding/kasasi » bukan untuk penetapan dismissal", 'r'),
             ("Perlawanan diperiksa dengan acara singkat", 'n')], res="Perlawanan, 14 hari"),
 dict(cat="Pemeriksaan Persiapan",
      q="Dalam pemeriksaan persiapan, hakim menilai gugatan penggugat kurang jelas dan memberi nasihat untuk memperbaikinya. "
        "Batas waktu perbaikan gugatan menurut UU Peradilan TUN adalah ...",
      n_soal="Dalam pemeriksaan persiapan, hakim menilai gugatan penggugat kurang jelas dan memberi nasihat untuk memperbaikinya. "
             "Batas waktu perbaikan gugatan menurut Undang-Undang Peradilan T U N adalah?",
      opts=["7 hari", "14 hari", "30 hari", "60 hari", "90 hari"],
      ans=2, trik="Perbaikan gugatan: 30 hari",
      steps=[("Pemeriksaan persiapan: Pasal 63", 'k'), ("Ciri hakim aktif: memberi nasihat perbaikan", 'n'),
             ("Jangka waktu perbaikan: 30 hari", 'n'), ("Jebakan: 14 hari (waktu perlawanan/banding)", 'r'),
             ("Tidak diperbaiki » gugatan dinyatakan tidak dapat diterima", 'n')], res="30 hari"),
 dict(cat="Penundaan KTUN",
      q="Warga menggugat SK pembongkaran rumahnya. Gugatan sudah didaftarkan, tetapi pembongkaran dijadwalkan minggu depan sehingga "
        "kerugiannya tak dapat dipulihkan. Langkah hukum yang tepat ...",
      n_soal="Warga menggugat S K pembongkaran rumahnya. Gugatan sudah didaftarkan, tetapi pembongkaran dijadwalkan minggu depan, sehingga "
             "kerugiannya tak dapat dipulihkan. Langkah hukum yang tepat adalah?",
      opts=["Tidak perlu apa-apa, gugatan otomatis menunda SK", "Mengajukan permohonan penundaan pelaksanaan KTUN",
            "Mencabut gugatan dan melapor polisi", "Mengajukan gugatan baru ke Pengadilan Negeri",
            "Menunggu putusan berkekuatan hukum tetap"],
      ans=1, trik="Gugatan TIDAK menunda, mohon penundaan",
      steps=[("Asas: gugatan tidak menunda pelaksanaan KTUN", 'k'), ("Jebakan: gugatan dikira otomatis menunda", 'r'),
             ("Pasal 67: boleh mohon penundaan", 'n'), ("Syarat: keadaan sangat mendesak & sangat merugikan", 'n'),
             ("Pembongkaran minggu depan » memenuhi syarat", 'n')], res="Mohon penundaan"),
 dict(cat="Asas Umum Pemerintahan yang Baik",
      q="Kepala dinas menerbitkan izin reklame untuk perusahaan milik adiknya, sementara pemohon lain dengan berkas lengkap ditolak "
        "tanpa alasan. Tindakan tersebut paling jelas melanggar AUPB berupa asas ...",
      n_soal="Kepala dinas menerbitkan izin reklame untuk perusahaan milik adiknya, sementara pemohon lain dengan berkas lengkap ditolak "
             "tanpa alasan. Tindakan tersebut paling jelas melanggar asas umum pemerintahan yang baik berupa asas apa?",
      opts=["Kemanfaatan", "Ketidakberpihakan", "Keterbukaan", "Kepentingan umum", "Kecermatan"],
      ans=1, trik="Pilih kasih keluarga = tidak netral",
      steps=[("AUPB: UU 30/2014 Pasal 10", 'k'), ("Inti kasus: berpihak pada keluarga", 'n'),
             ("Ketidakberpihakan: tidak diskriminatif, tanpa konflik kepentingan", 'n'), ("Keterbukaan » akses informasi, bukan inti kasus", 'r'),
             ("Kecermatan » kelengkapan dasar keputusan", 'r')], res="Ketidakberpihakan"),
 dict(cat="Hitung Tenggang Banding",
      q="Putusan PTUN diucapkan tanpa dihadiri penggugat, lalu salinan putusan diberitahukan secara sah kepadanya pada 3 Maret. "
        "Batas akhir penggugat mengajukan banding ke PT TUN adalah ...",
      n_soal="Putusan P T U N diucapkan tanpa dihadiri penggugat, lalu salinan putusan diberitahukan secara sah kepadanya pada tiga Maret. "
             "Batas akhir penggugat mengajukan banding ke P T T U N adalah tanggal berapa?",
      opts=["10 Maret", "14 Maret", "17 Maret", "2 April", "3 April"],
      ans=2, trik="Banding: 14 hari sejak diberitahukan",
      steps=[("Pasal 123: banding 14 hari", 'k'), ("Tidak hadir » dihitung sejak diberitahukan sah", 'n'),
             ("3 Maret + 14 hari = 17 Maret", 'n'), ("Jebakan: 2/3 April (pakai 30 hari)", 'r'),
             ("Jebakan: 14 Maret (dihitung dari tgl 1)", 'r')], res="17 Maret"),
 dict(cat="Penyalahgunaan Wewenang",
      q="Kepala daerah memakai dana yang dialokasikan untuk bantuan korban bencana guna merenovasi rumah dinasnya. Menurut UU "
        "Administrasi Pemerintahan, perbuatan ini tergolong ...",
      n_soal="Kepala daerah memakai dana yang dialokasikan untuk bantuan korban bencana guna merenovasi rumah dinasnya. Menurut Undang-Undang "
             "Administrasi Pemerintahan, perbuatan ini tergolong apa?",
      opts=["Melampaui wewenang", "Mencampuradukkan wewenang", "Bertindak sewenang-wenang", "Diskresi yang sah",
            "Delegasi wewenang"],
      ans=1, trik="Wewenang ada, tujuannya diselewengkan",
      steps=[("UU 30/2014 Pasal 17-18: 3 bentuk", 'k'), ("Melampaui » di luar masa/wilayah wewenang", 'r'),
             ("Sewenang-wenang » tanpa dasar kewenangan", 'r'), ("Mencampuradukkan » bertentangan dengan tujuan wewenang", 'n'),
             ("Dana bencana dipakai renovasi » mencampuradukkan", 'n')], res="Mencampuradukkan"),
 dict(cat="Alat Bukti",
      q="Berikut alat bukti dalam hukum acara Peradilan TUN, KECUALI ...",
      n_soal="Berikut ini adalah alat bukti dalam hukum acara Peradilan T U N, kecuali?",
      opts=["Surat atau tulisan", "Keterangan ahli", "Keterangan saksi", "Sumpah", "Pengetahuan hakim"],
      ans=3, trik="PTUN punya 'pengetahuan hakim', tanpa sumpah",
      steps=[("Pasal 100 UU PTUN: 5 alat bukti", 'k'), ("Surat, ahli, saksi, pengakuan, pengetahuan hakim", 'n'),
             ("Sumpah » alat bukti acara perdata", 'r'), ("Pengetahuan hakim » khas PTUN", 'n'),
             ("Jawaban KECUALI: sumpah", 'n')], res="Sumpah"),
 dict(cat="Eksekusi Putusan",
      q="Putusan PTUN yang telah berkekuatan hukum tetap mewajibkan pejabat mencabut SK, tetapi pejabat itu tetap tidak melaksanakannya. "
        "Menurut UU Peradilan TUN, pejabat tersebut dapat dikenakan ...",
      n_soal="Putusan P T U N yang telah berkekuatan hukum tetap mewajibkan pejabat mencabut S K, tetapi pejabat itu tetap tidak melaksanakannya. "
             "Menurut Undang-Undang Peradilan T U N, pejabat tersebut dapat dikenakan apa?",
      opts=["Pidana penjara langsung oleh hakim PTUN", "Uang paksa dan/atau sanksi administratif, serta diumumkan di media massa",
            "Penyitaan aset pribadi oleh juru sita", "Gugatan ulang dengan objek sama", "Tidak ada sanksi apa pun"],
      ans=1, trik="Eksekusi PTUN: uang paksa + sanksi + diumumkan",
      steps=[("Pasal 116 (UU 51/2009) mengatur upaya paksa", 'k'), ("Uang paksa dan/atau sanksi administratif", 'n'),
             ("Diumumkan di media massa cetak setempat", 'n'), ("Pidana penjara » bukan wewenang hakim PTUN", 'r'),
             ("Dilaporkan ke Presiden & DPR bila tetap membangkang", 'n')], res="Uang paksa & sanksi"),
 dict(cat="Integritas Calon Hakim",
      q="Teman kuliah Anda, kuasa hukum salah satu pihak, mengajak makan malam dan menanyakan arah pertimbangan majelis dalam perkara "
        "yang berkasnya sedang Anda telaah. Sikap Anda ...",
      opts=["Datang dan menjelaskan garis besarnya saja", "Menolak membahas perkara, menjaga jarak, dan melapor ke atasan bila berulang",
            "Memberi petunjuk agar ia menyiapkan bukti tambahan", "Datang tetapi meminta ia membayar sendiri",
            "Memblokir nomornya tanpa penjelasan"],
      ans=1, scores=[1, 5, 1, 2, 3], trik="Perkara berjalan = tidak boleh dibahas",
      steps=[("Kuasa hukum pihak = berpotensi konflik kepentingan", 'k'), ("Membocorkan arah pertimbangan » melanggar etika", 'r'),
             ("Memberi petunjuk » memihak salah satu pihak", 'r'), ("Tolak dengan sopan, tetap profesional", 'n'),
             ("Laporkan bila ada tekanan berulang", 'n')], res="Tolak & jaga jarak"),
    ])

# 10 Des 2026 - Short (sosmed, TANPA AUDIO): Analis Pengembangan Kompetensi ASN Ahli Pertama - seri 2
F['analis_bangkom2_short_20261210'] = dict(
    platform='short', formasi="Analis Pengembangan Kompetensi ASN Ahli Pertama", singkat="Analis Bangkom ASN",
    info=dict(pendidikan="S1/D4 sesuai formasi (mis. psikologi, manajemen, administrasi)",
              instansi="Instansi pusat & daerah (unit SDM/BPSDM) - pembina: LAN",
              tugas=["Menganalisis kebutuhan pengembangan kompetensi", "Merencanakan & merancang program pelatihan",
                     "Memantau & mengevaluasi hasil pelatihan ASN"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Analis Pengembangan Kompetensi A S N Ahli Pertama. "
           "Formasi ini untuk lulusan S1 sesuai kualifikasi instansi, seperti psikologi, manajemen, atau administrasi, dan ditempatkan di unit S D M instansi pusat maupun daerah, dengan Lembaga Administrasi Negara sebagai instansi pembina. "
           "Tugasnya menganalisis kebutuhan pengembangan kompetensi, merancang program pelatihan, serta mengevaluasi hasilnya. Yuk, langsung ke soalnya!",
    n_tutup="Mau latihan ratusan soal C P N S formasi Analis Pengembangan Kompetensi A S N lengkap dengan pembahasan terbaru? Dapatkan di fungsional titik id. Follow untuk soal formasi lainnya!",
    soals=[dict(cat="Jalur Pengembangan Kompetensi",
        q="Dimas, staf Bapenda kabupaten, ditugaskan sementara selama 3 bulan bekerja di Bapenda provinsi lain yang sistem pajak daringnya "
          "lebih maju, untuk menyerap cara kerjanya lalu kembali ke unit asal. Sebagai Analis Bangkom, bentuk dan jalur pengembangan "
          "kompetensi yang paling tepat dicatat adalah ...",
        opts=["Patok banding - jalur pelatihan klasikal", "Detasering - jalur pelatihan nonklasikal",
              "Magang - jalur pendidikan", "Bimbingan teknis - jalur pelatihan nonklasikal",
              "Penataran - jalur pelatihan nonklasikal"],
        ans=1, trik="Belajar sambil bekerja di luar kelas = nonklasikal",
        steps=[("Kunci: ditugaskan sementara bekerja di instansi lain", 'k'),
               ("Patok banding » kunjungan singkat, bukan 3 bulan", 'r'),
               ("Magang » bukan jalur pendidikan (bergelar)", 'r'),
               ("Bimtek & penataran » pelatihan klasikal", 'r'),
               ("Penugasan sementara = Detasering, nonklasikal", 'n')],
        res="Detasering - nonklasikal",
        t_steps=[1.9, 6.6, 10.35, 13.4, 16.9], t_ans=27.45)],   # VO pembahasan (rekaman TTS Ardi 14.46, dipotong)
    yt="Soal CPNS Analis Pengembangan Kompetensi ASN 2026-2027: Klasikal atau Nonklasikal? #Shorts",
    cap="", tags="#soalcpns #analispengembangankompetensi #analisbangkom #pengembangankompetensi #cpns2026 #formasicpns #fungsionalid",
)

# 11 Des 2026 - YouTube: Pembimbing Kemasyarakatan Terampil
F['pk_terampil_yt_20261211'] = dict(
    platform='yt', formasi="Pembimbing Kemasyarakatan Terampil", singkat="Pembimbing Kemasyarakatan",
    info=dict(pendidikan="D3 sesuai kualifikasi pada pengumuman resmi",
              instansi="Balai Pemasyarakatan (Bapas) - Kementerian Imigrasi dan Pemasyarakatan",
              tugas=["Membantu penelitian kemasyarakatan (litmas)", "Mendampingi anak & klien dalam proses hukum",
                     "Membimbing klien bebas bersyarat", "Mengawasi klien & melaporkan perkembangannya"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Pembimbing Kemasyarakatan Terampil. "
           "Formasi ini untuk lulusan D3 sesuai kualifikasi di pengumuman resmi, dan bertugas di Balai Pemasyarakatan atau Bapas. "
           "Tugasnya membantu penelitian kemasyarakatan, mendampingi anak dan klien dalam proses hukum, membimbing, serta mengawasi klien pemasyarakatan. "
           "Ada sebelas soal yang akan kita bahas. Siapkan kertas, dan yuk mulai!",
    n_tutup="Berapa skor kamu? Tulis di kolom komentar ya. Mau latihan ratusan soal C P N S formasi Pembimbing Kemasyarakatan, lengkap dengan pembahasan terbaru? "
            "Dapatkan di fungsional titik id. Jangan lupa like, subscribe, dan nyalakan lonceng untuk soal formasi lainnya!",
    soals=[
 dict(cat="Lingkup Tugas",
      q="Berikut ini yang BUKAN termasuk tugas Pembimbing Kemasyarakatan adalah ...",
      n_soal="Berikut ini yang bukan termasuk tugas Pembimbing Kemasyarakatan adalah?",
      opts=["Penelitian kemasyarakatan (litmas)", "Pendampingan anak dalam proses peradilan", "Penyidikan tindak pidana",
            "Pembimbingan klien pemasyarakatan", "Pengawasan klien pemasyarakatan"],
      ans=2, trik="PK: litmas, dampingi, bimbing, awasi",
      steps=[("Tugas PK: litmas, pendampingan", 'k'), ("+ pembimbingan & pengawasan klien", 'n'),
             ("Penyidikan » kewenangan penyidik (polisi dll.)", 'k'), ("Jebakan: pendampingan juga tugas PK", 'r'),
             ("Bukan tugas PK: penyidikan", 'n')], res="Penyidikan"),
 dict(cat="Syarat Diversi",
      q="Menurut UU Sistem Peradilan Pidana Anak, perkara berikut yang dapat diupayakan diversi adalah ...",
      n_soal="Menurut Undang-Undang Sistem Peradilan Pidana Anak, perkara berikut yang dapat diupayakan diversi adalah?",
      opts=["Anak 16 th, ancaman pidana 10 tahun", "Anak 15 th, ancaman 5 tahun, baru pertama kali",
            "Anak 17 th, ancaman 4 tahun, mengulangi tindak pidana", "Anak 16 th, ancaman 8 tahun, pertama kali",
            "Orang dewasa 19 th, ancaman 3 tahun"],
      ans=1, trik="Diversi: < 7 tahun & bukan pengulangan",
      steps=[("Syarat 1: ancaman pidana di bawah 7 tahun", 'k'), ("Syarat 2: bukan pengulangan tindak pidana", 'k'),
             ("Ancaman 10 & 8 tahun » tidak memenuhi", 'r'), ("Mengulangi tindak pidana » tidak memenuhi", 'r'),
             ("Usia 19 th » bukan anak (batas < 18)", 'n')], res="15 th, ancaman 5 th"),
 dict(cat="Anak < 12 Tahun",
      q="Seorang anak berusia 11 tahun diduga melakukan tindak pidana. Menurut UU SPPA, keputusan yang dapat diambil penyidik, "
        "PK, dan pekerja sosial profesional adalah ...",
      n_soal="Seorang anak berusia sebelas tahun diduga melakukan tindak pidana. Menurut Undang-Undang S P P A, keputusan yang dapat diambil penyidik, "
             "Pembimbing Kemasyarakatan, dan pekerja sosial profesional adalah?",
      opts=["Menahan anak di rutan dewasa", "Melimpahkan perkara ke pengadilan anak",
            "Menjatuhkan pidana penjara ringan", "Mewajibkan anak membayar denda",
            "Kembalikan ke orang tua/wali atau ikutkan program pembinaan"],
      ans=4, trik="Di bawah 12 tahun: tidak diproses pidana",
      steps=[("Anak berkonflik dengan hukum: 12 - < 18 th", 'k'), ("11 tahun » di bawah batas usia", 'n'),
             ("Keputusan bersama penyidik, PK, peksos", 'n'), ("Pilihan: kembali ke orang tua/wali", 'n'),
             ("Atau program pendidikan & pembinaan", 'k')], res="Orang tua / pembinaan"),
 dict(cat="Hitung PB",
      q="Seorang narapidana dipidana 3 tahun. Tanpa memperhitungkan remisi, ia baru memenuhi syarat masa pidana untuk "
        "pembebasan bersyarat setelah menjalani paling singkat ...",
      n_soal="Seorang narapidana dipidana tiga tahun. Tanpa memperhitungkan remisi, ia baru memenuhi syarat masa pidana untuk "
             "pembebasan bersyarat setelah menjalani paling singkat berapa lama?",
      opts=["9 bulan", "12 bulan", "18 bulan", "24 bulan", "30 bulan"],
      ans=3, trik="PB = 2/3 masa pidana (min. 9 bulan)",
      steps=[("Syarat PB: jalani 2/3 masa pidana", 'k'), ("Dan 2/3 itu paling sedikit 9 bulan", 'n'),
             ("3 tahun = 36 bulan", 'n'), ("2/3 x 36 = 24 bulan", 'n'),
             ("Jebakan: 1/2 x 36 = 18 bulan", 'r')], res="24 bulan"),
 dict(cat="Beban Kerja",
      q="Sebuah Bapas menangani 360 klien dengan 6 PK. Pimpinan menargetkan setiap PK menangani paling banyak 45 klien. "
        "Tambahan PK yang dibutuhkan adalah ...",
      n_soal="Sebuah Bapas menangani tiga ratus enam puluh klien dengan enam Pembimbing Kemasyarakatan. Pimpinan menargetkan setiap PK "
             "menangani paling banyak empat puluh lima klien. Berapa tambahan PK yang dibutuhkan?",
      opts=["1 orang", "2 orang", "6 orang", "8 orang", "15 orang"],
      ans=1, trik="Kebutuhan total - yang sudah ada",
      steps=[("Beban saat ini: 360 : 6 = 60 klien/PK", 'n'), ("Kebutuhan PK: 360 : 45 = 8 orang", 'k'),
             ("Sudah ada 6 PK", 'n'), ("Tambahan: 8 - 6 = 2 orang", 'n'),
             ("Jebakan: 8 = kebutuhan total, bukan tambahan", 'r')], res="2 orang"),
 dict(cat="Pengawasan",
      q="Klien pembebasan bersyarat tidak datang wajib lapor dua kali berturut-turut tanpa kabar. Langkah Anda yang paling tepat ...",
      n_soal="Klien pembebasan bersyarat tidak datang wajib lapor dua kali berturut-turut tanpa kabar. Langkah Anda yang paling tepat adalah?",
      opts=["Langsung mengusulkan pencabutan pembebasan bersyarat", "Menunggu sampai klien datang sendiri",
            "Mengunjungi/menghubungi klien, cari penyebab, catat & laporkan", "Meminta polisi menangkap klien",
            "Menghapus nama klien dari daftar wajib lapor"],
      ans=2, scores=[2, 1, 5, 2, 1], trik="Telusuri dulu, lalu tindak sesuai aturan",
      steps=[("Fungsi PK: membimbing & mengawasi", 'k'), ("Langsung cabut » belum tahu penyebabnya", 'r'),
             ("Menunggu/menghapus » lalai mengawasi", 'r'), ("Kunjungi atau hubungi klien & keluarga", 'n'),
             ("Catat temuan, laporkan ke atasan", 'n')], res="Telusuri & laporkan"),
 dict(cat="Pendampingan",
      q="Penyidik ingin segera memeriksa seorang anak, tetapi PK belum tiba. Penyidik meminta pemeriksaan dimulai tanpa PK. "
        "Sikap PK yang paling tepat ...",
      n_soal="Penyidik ingin segera memeriksa seorang anak, tetapi Pembimbing Kemasyarakatan belum tiba. Penyidik meminta pemeriksaan dimulai tanpa PK. "
             "Bagaimana sikap PK yang paling tepat?",
      opts=["Mengizinkan, nanti cukup membaca BAP", "Segera hadir; ingatkan anak wajib didampingi PK saat diperiksa",
            "Meminta orang tua menggantikan PK", "Menolak hadir karena jadwal padat", "Mendampingi lewat pesan singkat saja"],
      ans=1, scores=[1, 5, 2, 1, 2], trik="Anak diperiksa = wajib didampingi",
      steps=[("UU SPPA: tiap tingkat pemeriksaan, anak didampingi", 'k'), ("Pendamping: PK atau pendamping lain", 'n'),
             ("Izinkan tanpa PK » hak anak dilanggar", 'r'), ("Orang tua tidak menggantikan peran PK", 'r'),
             ("Segera hadir & koordinasi dengan penyidik", 'n')], res="Hadir & dampingi"),
 dict(cat="Wawancara",
      q="Saat wawancara litmas, pertanyaan yang paling efektif untuk menggali informasi seluas-luasnya tentang keluarga klien adalah ...",
      n_soal="Saat wawancara litmas, pertanyaan yang paling efektif untuk menggali informasi seluas-luasnya tentang keluarga klien adalah?",
      opts=["\"Ceritakan bagaimana hubungan Anda dengan keluarga?\"", "\"Apakah Anda dekat dengan ayah Anda?\"",
            "\"Anda tinggal bersama orang tua, bukan?\"", "\"Keluarga Anda baik-baik saja, kan?\"", "\"Berapa jumlah saudara Anda?\""],
      ans=0, trik="Pertanyaan terbuka = jawaban luas",
      steps=[("Gali informasi luas » pertanyaan terbuka", 'k'), ("Terbuka: 'ceritakan', 'bagaimana'", 'n'),
             ("Ya/tidak » pertanyaan tertutup", 'r'), ("'..., bukan?' » pertanyaan menggiring", 'r'),
             ("Jawaban: ceritakan hubungan keluarga", 'n')], res="Pertanyaan terbuka"),
 dict(cat="Verifikasi Data",
      q="Dalam wawancara, klien mengaku sudah bekerja tetap di sebuah bengkel. Agar data litmas akurat, langkah Anda berikutnya ...",
      n_soal="Dalam wawancara, klien mengaku sudah bekerja tetap di sebuah bengkel. Agar data litmas akurat, langkah Anda berikutnya adalah?",
      opts=["Langsung mencatatnya sebagai fakta", "Meminta klien bersumpah", "Mengabaikan informasi tersebut",
            "Konfirmasi ke pemilik bengkel, keluarga, atau lingkungan", "Meminta slip gaji palsu sebagai formalitas"],
      ans=3, scores=[2, 1, 1, 5, 1], trik="Satu sumber? Cek silang (triangulasi)",
      steps=[("Litmas harus objektif & terverifikasi", 'k'), ("Pengakuan klien = satu sumber saja", 'n'),
             ("Langsung dicatat » berisiko tidak akurat", 'r'), ("Cek silang: tempat kerja, keluarga, RT", 'n'),
             ("Data terverifikasi » rekomendasi tepat", 'n')], res="Cek silang data"),
 dict(cat="Restoratif",
      q="Ciri utama pendekatan keadilan restoratif dalam penyelesaian perkara anak adalah ...",
      n_soal="Ciri utama pendekatan keadilan restoratif dalam penyelesaian perkara anak adalah?",
      opts=["Menjatuhkan hukuman seberat-beratnya", "Mengutamakan pembalasan bagi korban", "Menyerahkan perkara sepenuhnya kepada polisi",
            "Menghindari pertemuan pelaku dan korban", "Pemulihan keadaan semula, melibatkan pelaku, korban & keluarga"],
      ans=4, trik="Restoratif = memulihkan, bukan membalas",
      steps=[("Restoratif: libatkan pelaku, korban, keluarga", 'k'), ("Tujuan: pemulihan pada keadaan semula", 'n'),
             ("Hukuman berat/pembalasan » retributif", 'r'), ("Pelaku & korban justru dipertemukan", 'r'),
             ("Jawaban: pemulihan keadaan semula", 'n')], res="Pemulihan, bukan balas"),
 dict(cat="Integritas",
      q="Keluarga klien menawarkan sejumlah uang agar hasil litmas merekomendasikan tindakan yang ringan. Sikap Anda ...",
      n_soal="Keluarga klien menawarkan sejumlah uang agar hasil litmas merekomendasikan tindakan yang ringan. Bagaimana sikap Anda?",
      opts=["Menerima asal rekomendasinya tetap wajar", "Menolak dengan sopan, jelaskan litmas objektif, laporkan",
            "Menerima lalu menyerahkannya ke kas kantor", "Menolak dengan marah di depan klien", "Meminta jumlahnya ditambah"],
      ans=1, scores=[1, 5, 2, 3, 1], trik="Tolak, jelaskan, laporkan",
      steps=[("Litmas = dasar putusan, wajib objektif", 'k'), ("Uang demi rekomendasi = suap/gratifikasi", 'n'),
             ("Diserahkan ke kas » tetap menerima suap", 'r'), ("Marah-marah » tidak profesional", 'r'),
             ("Tolak sopan, jelaskan, laporkan", 'n')], res="Tolak & laporkan"),
    ])

# 11 Des 2026 - Short (sosmed, TANPA AUDIO): Soal CPNS Kemdiktisaintek (lintas jabatan)
F['kemdiktisaintek_short_20261211'] = dict(
    platform='short', formasi="Kementerian Pendidikan Tinggi, Sains, dan Teknologi", singkat="Kemdiktisaintek",
    info=dict(pendidikan="Sesuai jabatan: D3/S1, dosen minimal S2",
              instansi="Kemdiktisaintek pusat, LLDikti & PTN",
              tugas=["Mendidik, meneliti & mengabdi (dosen)", "Mengelola laboratorium & layanan akademik",
                     "Mendukung kebijakan & penjaminan mutu dikti"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S Kementerian Pendidikan Tinggi, Sains, dan Teknologi. "
           "Formasinya lintas jabatan, dari D3, S1, sampai dosen yang minimal S2, dan ditempatkan di kementerian pusat, L L Dikti, serta perguruan tinggi negeri. "
           "Tugasnya mulai dari mendidik dan meneliti, mengelola laboratorium dan layanan akademik, sampai mendukung kebijakan dan penjaminan mutu pendidikan tinggi. Yuk, langsung ke soalnya!",
    n_tutup="Mau latihan ratusan soal C P N S Kemdiktisaintek lengkap dengan pembahasan terbaru? Dapatkan di fungsional titik id. Follow untuk soal formasi lainnya!",
    soals=[dict(cat="Standar Nasional Dikti",
        q="Rani, mahasiswa program sarjana semester 3, mengambil 22 sks. Berdasarkan Permendiktisaintek Nomor 39 Tahun 2025 "
          "tentang Penjaminan Mutu Pendidikan Tinggi, total beban kegiatan belajar Rani dalam satu semester adalah ...",
        opts=["880 jam", "990 jam", "1.080 jam", "1.100 jam", "3.740 menit"],
        ans=1, trik="sks x 45 = jam belajar per semester",
        steps=[("Kunci: 1 sks = 45 jam per semester", 'k'),
               ("22 sks x 45 jam = 990 jam", 'n'),
               ("1.080 jam = 24 sks (batas maks semester 3)", 'r'),
               ("3.740 menit » aturan lama 170 menit/minggu", 'r'),
               ("22 sks di bawah batas 24 sks » sah", 'n')],
        res="990 jam",
        t_steps=[2.1, 7.9, 15.2, 22.8, 29.4], t_ans=38.6)],   # VO rekaman TTS Ardi 11 Des 10.24, dipotong (whisper)
    yt="Soal CPNS Kemdiktisaintek 2026-2027: 1 SKS Berapa Jam Menurut Aturan Terbaru? #Shorts",
    cap="", tags="#soalcpns #kemdiktisaintek #cpnskemdiktisaintek #sndikti #cpns2026 #formasicpns #fungsionalid",
)


# 11 Des 2026 - YouTube: Asisten Pembimbing Kemasyarakatan Terampil (Kemenimipas) - naskah VO satu file utk Gemini TTS
F['apk_terampil_yt_20261211'] = dict(
    platform='yt', formasi="Asisten Pembimbing Kemasyarakatan Terampil", singkat="Asisten PK Terampil",
    info=dict(pendidikan="D3 sesuai kualifikasi pada pengumuman resmi",
              instansi="Balai Pemasyarakatan (Bapas) - Kementerian Imigrasi dan Pemasyarakatan",
              tugas=["Asistensi penelitian kemasyarakatan (litmas)", "Asistensi pendampingan anak & klien",
                     "Asistensi pembimbingan & pengawasan klien", "Administrasi & laporan bimbingan kemasyarakatan"]),
    n_buka="Halo, Sahabat Fungsional! Apa kabar? Kali ini kita santai bahas soal C P N S formasi Asisten Pembimbing Kemasyarakatan Terampil, ya. "
           "Formasi ini untuk lulusan D3 sesuai kualifikasi di pengumuman resmi, dan nantinya Anda bertugas di Balai Pemasyarakatan, atau Bapas. "
           "Tugasnya membantu Pembimbing Kemasyarakatan, mulai dari penelitian kemasyarakatan, pendampingan, sampai pembimbingan dan pengawasan klien. "
           "Ada sebelas soal yang akan kita bahas bareng. Siapkan kertas dan pena, lalu kita mulai pelan-pelan.",
    n_tutup="Nah, gimana? Berapa soal yang berhasil Anda jawab? Coba tulis skornya di kolom komentar, ya. "
            "Kalau Anda mau latihan ratusan soal C P N S formasi Asisten Pembimbing Kemasyarakatan, lengkap dengan pembahasan terbaru, semuanya ada di fungsional titik id. "
            "Jangan lupa like, subscribe, dan nyalakan loncengnya supaya nggak ketinggalan soal formasi berikutnya. Semangat terus, dan sampai jumpa!",
    soals=[
 dict(cat="Unit Kerja",
      q="Unit pelaksana teknis pemasyarakatan yang menjadi tempat utama Asisten Pembimbing Kemasyarakatan menjalankan tugas bimbingan kemasyarakatan adalah ...",
      n_soal="Soal pertama. Di unit pelaksana teknis pemasyarakatan mana Asisten Pembimbing Kemasyarakatan terutama menjalankan tugas bimbingan kemasyarakatan?",
      opts=["Lembaga Pemasyarakatan (Lapas)", "Rumah Tahanan Negara (Rutan)", "Balai Pemasyarakatan (Bapas)",
            "Rumah Penyimpanan Benda Sitaan (Rupbasan)", "Rumah Detensi Imigrasi (Rudenim)"],
      ans=2, trik="Bimbingan kemasyarakatan = Bapas",
      steps=[("Kata kunci: bimbingan kemasyarakatan", 'k'), ("Bapas » litmas, pendampingan, bimbingan, pengawasan", 'n'),
             ("Lapas » pembinaan narapidana", 'r'), ("Rutan » perawatan tahanan", 'r'),
             ("Rudenim » urusan keimigrasian", 'r')], res="Bapas"),
 dict(cat="Istilah Pemasyarakatan",
      q="Seseorang yang berada dalam pembimbingan dan pengawasan Bapas, misalnya setelah mendapat pembebasan bersyarat, disebut ...",
      n_soal="Soal kedua. Seseorang yang berada dalam pembimbingan dan pengawasan Bapas, misalnya setelah mendapat pembebasan bersyarat, disebut apa?",
      opts=["Klien pemasyarakatan", "Tahanan", "Narapidana", "Anak Binaan", "Tersangka"],
      ans=0, trik="Dibimbing Bapas = klien",
      steps=[("Kata kunci: dibimbing & diawasi BAPAS", 'k'), ("Istilahnya: klien pemasyarakatan", 'n'),
             ("Narapidana » menjalani pidana di Lapas", 'r'), ("Tahanan » di Rutan, belum diputus", 'r'),
             ("Anak Binaan » anak di LPKA", 'r')], res="Klien"),
 dict(cat="Anak Berhadapan dengan Hukum",
      q="Dimas, 15 tahun, diduga melakukan pencurian sepeda motor. Menurut UU Sistem Peradilan Pidana Anak, Dimas termasuk kategori ...",
      n_soal="Soal ketiga. Dimas, lima belas tahun, diduga melakukan pencurian sepeda motor. Menurut Undang-Undang Sistem Peradilan Pidana Anak, Dimas termasuk kategori apa?",
      opts=["Anak Korban", "Anak Saksi", "Anak Binaan", "Anak yang Berkonflik dengan Hukum", "Anak Terlantar"],
      ans=3, trik="Diduga pelaku, 12-18 th = berkonflik dengan hukum",
      steps=[("ABH: berkonflik, korban, saksi", 'n'), ("Dimas diduga PELAKU tindak pidana", 'k'),
             ("Usia 12 s.d. belum 18 tahun", 'n'), ("» Anak yang Berkonflik dengan Hukum", 'n'),
             ("Jebakan: Anak Binaan » sudah di LPKA", 'r')], res="Berkonflik dengan hukum"),
 dict(cat="Penahanan Anak",
      q="Menurut UU SPPA, penahanan terhadap anak hanya dapat dilakukan bila anak berusia paling rendah ... dan diduga melakukan tindak pidana dengan ancaman pidana penjara 7 tahun atau lebih.",
      n_soal="Soal keempat. Menurut Undang-Undang Sistem Peradilan Pidana Anak, penahanan terhadap anak hanya boleh dilakukan bila anak berusia paling rendah berapa tahun, dan ancaman pidananya tujuh tahun atau lebih?",
      opts=["12 tahun", "13 tahun", "16 tahun", "17 tahun", "14 tahun"],
      ans=4, trik="Tahan anak: min 14 th + ancaman ≥ 7 th",
      steps=[("Dua syarat penahanan anak", 'k'), ("Usia paling rendah 14 tahun", 'n'),
             ("Ancaman pidana 7 tahun atau lebih", 'n'), ("Jebakan: 12 th » batas usia ABH", 'r'),
             ("Penahanan anak = upaya terakhir", 'n')], res="14 tahun"),
 dict(cat="Sidang TPP",
      q="Hasil penelitian kemasyarakatan seorang klien dibahas bersama untuk menentukan rekomendasi program pembimbingan. Forum yang membahasnya adalah ...",
      n_soal="Soal kelima. Hasil penelitian kemasyarakatan seorang klien dibahas bersama untuk menentukan rekomendasi program pembimbingan. Forum apa yang membahasnya?",
      opts=["Rapat koordinasi kepolisian", "Sidang Tim Pengamat Pemasyarakatan (TPP)", "Sidang pengadilan negeri",
            "Musyawarah desa", "Rapat dinas sosial"],
      ans=1, trik="Hasil litmas dibahas di Sidang TPP",
      steps=[("Kata kunci: bahas litmas, rekomendasi program", 'k'), ("Forumnya: Sidang Tim Pengamat Pemasyarakatan", 'n'),
             ("Anggota: pejabat & petugas pemasyarakatan", 'n'), ("Pengadilan » memeriksa perkara, bukan program", 'r'),
             ("Kepolisian/desa » bukan forum pemasyarakatan", 'r')], res="Sidang TPP"),
 dict(cat="Kepatuhan Wajib Lapor",
      q="Seorang klien dijadwalkan wajib lapor 12 kali selama setahun, tetapi hanya hadir 9 kali. Persentase kepatuhan wajib lapornya adalah ...",
      n_soal="Soal keenam. Seorang klien dijadwalkan wajib lapor dua belas kali selama setahun, tetapi hanya hadir sembilan kali. Berapa persentase kepatuhan wajib lapornya?",
      opts=["25%", "75%", "90%", "33%", "133%"],
      ans=1, trik="Kepatuhan = hadir : dijadwalkan",
      steps=[("Hadir = 9, jadwal = 12", 'n'), ("Kepatuhan = 9 : 12", 'k'),
             ("= 0,75 = 75%", 'n'), ("Jebakan: 3 : 12 = 25% (itu yang absen)", 'r'),
             ("12 : 9 = 133% » terbalik", 'r')], res="75%"),
 dict(cat="Perencanaan Kunjungan",
      q="Hari ini Anda membantu kunjungan rumah ke 6 klien. Setiap kunjungan memakan waktu 45 menit, dan perjalanan antarlokasi rata-rata 30 menit sebanyak 6 kali. Total waktu yang diperlukan adalah ...",
      n_soal="Soal ketujuh. Hari ini Anda membantu kunjungan rumah ke enam klien. Setiap kunjungan empat puluh lima menit, dan perjalanan antarlokasi rata-rata tiga puluh menit sebanyak enam kali. Berapa total waktu yang diperlukan?",
      opts=["4,5 jam", "6 jam", "3 jam", "8 jam", "7,5 jam"],
      ans=4, trik="Waktu kunjungan + waktu perjalanan",
      steps=[("Kunjungan = 6 x 45 = 270 menit", 'n'), ("Perjalanan = 6 x 30 = 180 menit", 'n'),
             ("Total = 450 menit", 'k'), ("450 : 60 = 7,5 jam", 'n'),
             ("Jebakan: lupa perjalanan » 4,5 jam", 'r')], res="7,5 jam"),
 dict(cat="Kunjungan Rumah",
      q="Saat Anda datang untuk kunjungan rumah sesuai jadwal, klien ternyata tidak ada di rumah. Yang ada hanya ibunya. Tindakan yang paling tepat adalah ...",
      n_soal="Soal kedelapan. Saat Anda datang untuk kunjungan rumah sesuai jadwal, klien ternyata tidak ada di rumah, yang ada hanya ibunya. Apa tindakan yang paling tepat?",
      opts=["Langsung melaporkan klien melanggar", "Pulang tanpa mencatat apa pun", "Menggali informasi dari ibunya, mencatat hasil kunjungan, dan menjadwalkan ulang",
            "Menunggu di rumah klien sampai malam", "Meminta ibunya menandatangani laporan atas nama klien"],
      ans=2, scores=[2, 1, 5, 2, 1], trik="Gali info, catat, jadwal ulang",
      steps=[("Klien tidak ada » belum tentu melanggar", 'k'), ("Keluarga = sumber informasi penting", 'n'),
             ("Catat hasil kunjungan apa adanya", 'n'), ("Jadwalkan ulang & laporkan ke PK", 'n'),
             ("Jebakan: ibu tanda tangan atas nama klien", 'r')], res="Gali info & jadwal ulang"),
 dict(cat="Kerahasiaan Data",
      q="Seorang tetangga klien bertanya kepada Anda tentang kasus pidana yang pernah dilakukan klien. Sikap Anda ...",
      n_soal="Soal kesembilan. Seorang tetangga klien bertanya kepada Anda tentang kasus pidana yang pernah dilakukan klien. Bagaimana sikap Anda?",
      opts=["Menceritakan secukupnya agar tetangga waspada", "Menolak dengan sopan karena data klien bersifat rahasia",
            "Menceritakan semua agar tidak ada salah paham", "Meminta tetangga bertanya ke polisi", "Pura-pura tidak mengenal klien"],
      ans=1, scores=[2, 5, 1, 3, 2], trik="Data klien = rahasia jabatan",
      steps=[("Data perkara klien bersifat rahasia", 'k'), ("Membocorkan » stigma, ganggu reintegrasi", 'r'),
             ("Tolak dengan sopan, tetap ramah", 'n'), ("Pura-pura tidak kenal » tidak jujur", 'r'),
             ("Jaga martabat & privasi klien", 'n')], res="Tolak sopan, rahasiakan"),
 dict(cat="Analisis Diversi",
      q="Dari 40 perkara anak yang diupayakan diversi di sebuah wilayah, 26 perkara berhasil mencapai kesepakatan diversi. Persentase keberhasilan diversinya adalah ...",
      n_soal="Soal kesepuluh. Dari empat puluh perkara anak yang diupayakan diversi di sebuah wilayah, dua puluh enam perkara berhasil mencapai kesepakatan. Berapa persentase keberhasilan diversinya?",
      opts=["65%", "35%", "26%", "54%", "74%"],
      ans=0, trik="Berhasil dibagi seluruh upaya",
      steps=[("Berhasil = 26, diupayakan = 40", 'n'), ("26 : 40 = 0,65", 'k'),
             ("= 65%", 'n'), ("Jebakan: 14 : 40 = 35% (yang gagal)", 'r'),
             ("Jebakan: 26% » angka mentah", 'r')], res="65%"),
 dict(cat="Reintegrasi Sosial",
      q="Seorang klien bebas bersyarat sulit mendapat pekerjaan karena tidak punya keterampilan. Langkah yang paling tepat untuk mendukung reintegrasinya adalah ...",
      n_soal="Soal terakhir nih. Seorang klien bebas bersyarat sulit mendapat pekerjaan karena tidak punya keterampilan. Langkah apa yang paling tepat untuk mendukung reintegrasinya?",
      opts=["Membiarkan karena itu urusan pribadi klien", "Memberinya uang pribadi agar bisa usaha", "Mencarikan pekerjaan di kantor Anda sendiri",
            "Mengusulkan rujukan ke program pelatihan kerja mitra Bapas", "Menyarankan ia pindah kota"],
      ans=3, scores=[1, 2, 2, 5, 1], trik="Hubungkan klien dengan mitra & program",
      steps=[("Tujuan bimbingan: reintegrasi sosial", 'k'), ("Keterampilan kerja = kebutuhan utama klien", 'n'),
             ("Rujuk ke pelatihan kerja/mitra Bapas", 'n'), ("Uang pribadi » tidak profesional", 'r'),
             ("Dibiarkan » risiko klien mengulang", 'r')], res="Rujuk pelatihan kerja"),
    ])

# 11 Des 2026 - Short (sosmed, TANPA AUDIO): Asisten Pembimbing Kemasyarakatan Terampil - seri short 1
F['apk_terampil_short_20261211'] = dict(
    platform='short', formasi="Asisten Pembimbing Kemasyarakatan Terampil", singkat="Asisten PK Terampil",
    info=dict(pendidikan="D3 sesuai kualifikasi pada pengumuman resmi",
              instansi="Balai Pemasyarakatan (Bapas) - Kementerian Imigrasi dan Pemasyarakatan",
              tugas=["Asistensi penelitian kemasyarakatan (litmas)", "Asistensi pendampingan anak & klien",
                     "Asistensi pembimbingan & pengawasan klien"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S formasi Asisten Pembimbing Kemasyarakatan Terampil. "
           "Formasi ini untuk lulusan D3 sesuai kualifikasi di pengumuman resmi, dan nantinya Anda bertugas di Balai Pemasyarakatan, atau Bapas. "
           "Tugasnya membantu Pembimbing Kemasyarakatan, mulai dari penelitian kemasyarakatan, pendampingan, sampai pembimbingan dan pengawasan klien. Yuk, langsung ke soalnya!",
    n_tutup="Mau latihan ratusan soal C P N S formasi Asisten Pembimbing Kemasyarakatan lengkap dengan pembahasan terbaru? Dapatkan di fungsional titik id. Follow untuk soal formasi lainnya!",
    soals=[dict(cat="Litmas Anak (UU SPPA)",
        q="Permintaan penyidik atas penelitian kemasyarakatan (litmas) seorang anak diterima Bapas pada Senin pukul 10.00. "
          "Rudi, Asisten PK, membantu PK menyusun litmas tersebut. Menurut UU Nomor 11 Tahun 2012 tentang SPPA, "
          "batas paling lambat hasil litmas diserahkan kepada penyidik adalah ...",
        opts=["Rabu pukul 10.00", "Kamis pukul 10.00", "Kamis pukul 16.00", "Jumat pukul 10.00", "Senin pekan berikutnya"],
        ans=1, trik="3 x 24 jam = 3 hari kemudian, jam yang sama",
        steps=[("Kunci: litmas diserahkan maks 3 x 24 jam", 'k'),
               ("Dihitung sejak permintaan diterima: Senin 10.00", 'n'),
               ("Senin 10.00 + 72 jam = Kamis 10.00", 'n'),
               ("Kamis 16.00 » salah, hitungan jam bukan jam kerja", 'r'),
               ("Jumat 10.00 » sudah 4 x 24 jam, terlambat", 'r')],
        res="Kamis pukul 10.00",
        t_steps=[2.7, 7.7, 12.2, 17.1, 22.9], t_ans=33.2)],   # VO rekaman TTS Ardi 11 Des 13.52, dipotong (whisper)
    yt="Soal CPNS Asisten Pembimbing Kemasyarakatan 2026-2027: Batas Waktu Litmas Anak #Shorts",
    cap="", tags="#soalcpns #asistenpembimbingkemasyarakatan #pembimbingkemasyarakatan #bapas #kemenimipas #cpns2026 #fungsionalid",
)


# 12 Des 2026 - YouTube: Soal CPNS Kemendikdasmen lintas jabatan (guru SNT + tenaga teknis) - naskah VO satu file utk Gemini TTS
F['kemendikdasmen_yt_20261212'] = dict(
    platform='yt', formasi="Kementerian Pendidikan Dasar dan Menengah (Kemendikdasmen)", singkat="Kemendikdasmen",
    info=dict(pendidikan="D3 s.d. S2 sesuai jabatan yang dilamar",
              instansi="Sekolah Nasional Terintegrasi, Unit Utama Pusat & UPT Kemendikdasmen",
              tugas=["Guru di Sekolah Nasional Terintegrasi", "Tenaga teknis di pusat & UPT",
                     "Pengelolaan data & layanan pendidikan", "Mendukung mutu pembelajaran dasar & menengah"]),
    n_buka="Halo, Sahabat Fungsional! Apa kabar? Kali ini kita santai bahas soal C P N S Kementerian Pendidikan Dasar dan Menengah, atau Kemendikdasmen, ya. "
           "Tahun ini Kemendikdasmen membuka tiga ribu seratus delapan puluh tujuh formasi, termasuk seribu seratus lima puluh empat formasi guru untuk Sekolah Nasional Terintegrasi, "
           "ditambah tenaga teknis di kantor pusat dan unit pelaksana teknis, untuk lulusan D3 sampai S2. Pendaftarannya sampai dua puluh satu Desember dua ribu dua puluh enam. "
           "Ada sebelas soal lintas jabatan yang akan kita bahas bareng. Siapkan kertas dan pena, lalu kita mulai pelan-pelan.",
    n_tutup="Nah, gimana? Berapa soal yang berhasil Anda jawab? Coba tulis skornya di kolom komentar, ya. "
            "Kalau Anda mau latihan ratusan soal C P N S Kemendikdasmen, lengkap dengan pembahasan terbaru, semuanya ada di fungsional titik id. "
            "Jangan lupa like, subscribe, dan nyalakan loncengnya supaya nggak ketinggalan soal formasi berikutnya. Semangat terus, dan sampai jumpa!",
    soals=[
 dict(cat="Pembelajaran Mendalam",
      q="Pendekatan pembelajaran mendalam (deep learning) yang didorong Kemendikdasmen bertumpu pada tiga prinsip, yaitu ...",
      n_soal="Soal pertama. Pendekatan pembelajaran mendalam yang didorong Kemendikdasmen bertumpu pada tiga prinsip. Apa saja?",
      opts=["Cepat, tepat, dan hemat", "Berkesadaran, bermakna, dan menggembirakan", "Disiplin, patuh, dan teratur",
            "Hafalan, latihan, dan ujian", "Mandiri, kompetitif, dan individual"],
      ans=1, trik="Mindful, meaningful, joyful",
      steps=[("Tiga prinsip pembelajaran mendalam", 'k'), ("Berkesadaran » murid sadar tujuan belajarnya", 'n'),
             ("Bermakna » terhubung dengan kehidupan nyata", 'n'), ("Menggembirakan » suasana belajar positif", 'n'),
             ("Jebakan: hafalan-latihan-ujian", 'r')], res="Berkesadaran, bermakna, menggembirakan"),
 dict(cat="Penerimaan Murid Baru",
      q="Orang tua Raka dipindahtugaskan ke kota lain sehingga Raka perlu mendaftar ke SMP di kota tersebut. Dalam Sistem Penerimaan Murid Baru (SPMB), jalur yang paling sesuai adalah ...",
      n_soal="Soal kedua. Orang tua Raka dipindahtugaskan ke kota lain, sehingga Raka perlu mendaftar SMP di kota itu. Dalam Sistem Penerimaan Murid Baru, jalur apa yang paling sesuai?",
      opts=["Jalur prestasi", "Jalur afirmasi", "Jalur mutasi", "Jalur zonasi khusus", "Jalur mandiri"],
      ans=2, trik="Pindah tugas orang tua = mutasi",
      steps=[("SPMB: domisili, afirmasi, mutasi, prestasi", 'n'), ("Kata kunci: orang tua PINDAH TUGAS", 'k'),
             ("» jalur mutasi", 'n'), ("Afirmasi » keluarga tidak mampu/disabilitas", 'r'),
             ("Jebakan: 'zonasi' » istilah PPDB lama", 'r')], res="Jalur mutasi"),
 dict(cat="Tes Kemampuan Akademik",
      q="Tes Kemampuan Akademik (TKA) yang diselenggarakan Kemendikdasmen untuk murid SD, SMP, dan SMA memiliki karakter ...",
      n_soal="Soal ketiga. Tes Kemampuan Akademik yang diselenggarakan Kemendikdasmen untuk murid S D, S M P, dan S M A memiliki karakter seperti apa?",
      opts=["Wajib dan menentukan kelulusan", "Hanya untuk murid kelas unggulan", "Pengganti seluruh ujian sekolah",
            "Tidak wajib dan tidak menentukan kelulusan", "Hanya diadakan di sekolah swasta"],
      ans=3, trik="TKA ≠ ujian nasional penentu lulus",
      steps=[("TKA » mengukur capaian akademik individu", 'k'), ("Sifatnya tidak wajib", 'n'),
             ("Tidak menentukan kelulusan", 'n'), ("Jebakan: TKA = UN yang wajib", 'r'),
             ("Kelulusan tetap ditentukan satuan pendidikan", 'n')], res="Tidak wajib, tidak menentukan lulus"),
 dict(cat="Asesmen Nasional",
      q="Dalam Asesmen Nasional, Asesmen Kompetensi Minimum (AKM) mengukur dua kompetensi dasar murid, yaitu ...",
      n_soal="Soal keempat. Dalam Asesmen Nasional, Asesmen Kompetensi Minimum mengukur dua kompetensi dasar murid. Apa saja?",
      opts=["Literasi membaca dan numerasi", "Bahasa Inggris dan sains", "Hafalan dan kecepatan menulis",
            "Olahraga dan seni", "Pendidikan agama dan PPKn"],
      ans=0, trik="AKM = literasi + numerasi",
      steps=[("Asesmen Nasional: AKM, survei karakter, survei lingkungan", 'n'), ("AKM » kompetensi minimum", 'k'),
             ("Literasi membaca & numerasi", 'n'), ("Karakter » diukur lewat survei karakter", 'r'),
             ("Jebakan: mata pelajaran tertentu", 'r')], res="Literasi & numerasi"),
 dict(cat="Data Pendidikan",
      q="Data murid, guru, rombongan belajar, dan sarana prasarana satuan pendidikan dikelola secara nasional melalui sistem ...",
      n_soal="Soal kelima. Data murid, guru, rombongan belajar, dan sarana prasarana satuan pendidikan dikelola secara nasional melalui sistem apa?",
      opts=["SIASN", "SIPD", "SSCASN", "e-Kinerja", "Dapodik"],
      ans=4, trik="Data pokok pendidikan = Dapodik",
      steps=[("Kata kunci: data murid, guru, sekolah", 'k'), ("Dapodik » Data Pokok Pendidikan", 'n'),
             ("SIASN » data kepegawaian ASN", 'r'), ("SSCASN » pendaftaran seleksi ASN", 'r'),
             ("SIPD » perencanaan pemerintah daerah", 'r')], res="Dapodik"),
 dict(cat="Beban Kerja Guru",
      q="Guru wajib memenuhi beban mengajar minimal 24 jam tatap muka per minggu. Bu Sari mengajar 6 rombel, masing-masing 3 JP per minggu. Kekurangan jam mengajarnya adalah ...",
      n_soal="Soal keenam. Guru wajib memenuhi beban mengajar minimal dua puluh empat jam tatap muka per minggu. Bu Sari mengajar enam rombel, masing-masing tiga jam pelajaran per minggu. Berapa kekurangan jam mengajarnya?",
      opts=["3 JP", "6 JP", "18 JP", "9 JP", "Tidak kurang"],
      ans=1, trik="Hitung JP terpenuhi, lalu kurangi dari 24",
      steps=[("JP terpenuhi = 6 x 3 = 18", 'n'), ("Wajib minimal 24 JP", 'k'),
             ("Kekurangan = 24 - 18 = 6 JP", 'n'), ("Jebakan: 18 » itu yang sudah terpenuhi", 'r'),
             ("Batas maksimal beban mengajar 40 JP", 'n')], res="6 JP"),
 dict(cat="Kebutuhan Guru",
      q="Sebuah sekolah memiliki 540 murid dan menargetkan rasio guru : murid = 1 : 20. Saat ini tersedia 22 guru. Kekurangan gurunya adalah ...",
      n_soal="Soal ketujuh. Sebuah sekolah memiliki lima ratus empat puluh murid dan menargetkan rasio guru dan murid satu banding dua puluh. Saat ini ada dua puluh dua guru. Berapa kekurangan gurunya?",
      opts=["27 guru", "4 guru", "5 guru", "7 guru", "2 guru"],
      ans=2, trik="Kebutuhan = murid : 20",
      steps=[("Kebutuhan = 540 : 20 = 27 guru", 'k'), ("Tersedia = 22 guru", 'n'),
             ("Kekurangan = 27 - 22 = 5 guru", 'n'), ("Jebakan: 27 » itu kebutuhan total", 'r'),
             ("Bandingkan selalu dengan yang tersedia", 'n')], res="5 guru"),
 dict(cat="Analisis Hasil Belajar",
      q="Dari 32 murid di satu kelas, 28 murid mencapai tujuan pembelajaran. Persentase murid yang mencapai tujuan pembelajaran adalah ...",
      n_soal="Soal kedelapan. Dari tiga puluh dua murid di satu kelas, dua puluh delapan murid mencapai tujuan pembelajaran. Berapa persentasenya?",
      opts=["12,5%", "80%", "28%", "90%", "87,5%"],
      ans=4, trik="Tercapai dibagi jumlah murid",
      steps=[("Tercapai = 28, jumlah = 32", 'n'), ("28 : 32 = 7 : 8", 'k'),
             ("7 : 8 = 0,875 = 87,5%", 'n'), ("Jebakan: 4 : 32 = 12,5% (belum tercapai)", 'r'),
             ("28% » angka mentah", 'r')], res="87,5%"),
 dict(cat="Pembelajaran Berdiferensiasi",
      q="Di kelas Anda, sebagian murid sudah cepat paham, sebagian masih kesulitan memahami konsep dasar. Langkah yang paling tepat adalah ...",
      n_soal="Soal kesembilan. Di kelas Anda, sebagian murid sudah cepat paham, sebagian lagi masih kesulitan memahami konsep dasar. Langkah apa yang paling tepat?",
      opts=["Mengajar dengan cara yang sama agar adil", "Fokus pada murid yang cepat paham saja", "Menunda materi sampai semua murid paham",
            "Menyesuaikan proses dan dukungan belajar sesuai kebutuhan murid", "Memberi tugas tambahan kepada murid yang lambat"],
      ans=3, scores=[2, 1, 2, 5, 3], trik="Kebutuhan beragam = berdiferensiasi",
      steps=[("Kemampuan murid berbeda-beda", 'k'), ("Sesuaikan proses, materi & dukungan", 'n'),
             ("Murid cepat » pengayaan", 'n'), ("Murid kesulitan » pendampingan", 'n'),
             ("Jebakan: sama rata = adil", 'r')], res="Pembelajaran berdiferensiasi"),
 dict(cat="Pencegahan Kekerasan",
      q="Seorang murid melapor kepada Anda bahwa ia terus dirundung teman sekelasnya. Tindakan yang paling tepat adalah ...",
      n_soal="Soal kesepuluh. Seorang murid melapor kepada Anda bahwa ia terus dirundung teman sekelasnya. Apa tindakan yang paling tepat?",
      opts=["Menyuruhnya membalas agar tidak diremehkan", "Mendengarkan, menjamin keamanannya, dan meneruskan ke Tim Pencegahan dan Penanganan Kekerasan (TPPK) sekolah",
            "Menganggapnya candaan biasa", "Langsung menghukum pelaku di depan kelas", "Meminta murid pindah kelas"],
      ans=1, scores=[1, 5, 1, 2, 2], trik="Dengar, lindungi, teruskan ke TPPK",
      steps=[("Laporan perundungan wajib ditanggapi", 'k'), ("Dengarkan & jamin keamanan korban", 'n'),
             ("Teruskan ke TPPK sesuai prosedur", 'n'), ("Hukum di depan kelas » bukan penanganan tepat", 'r'),
             ("Jebakan: dianggap candaan", 'r')], res="Teruskan ke TPPK"),
 dict(cat="Integritas Pendidik",
      q="Menjelang pembagian rapor, orang tua murid memberi Anda hadiah mahal dan meminta nilai anaknya dinaikkan. Sikap Anda ...",
      n_soal="Soal terakhir nih. Menjelang pembagian rapor, orang tua murid memberi Anda hadiah mahal dan meminta nilai anaknya dinaikkan. Bagaimana sikap Anda?",
      opts=["Menolak dengan sopan dan menjelaskan bahwa nilai diberikan berdasarkan hasil belajar", "Menerima hadiah tetapi nilai tidak diubah",
            "Menerima dan menaikkan sedikit nilainya", "Menolak dan memarahi orang tua tersebut", "Meminta hadiah diganti uang"],
      ans=0, scores=[5, 2, 1, 3, 1], trik="Nilai = hasil belajar, bukan hadiah",
      steps=[("Hadiah terkait nilai = gratifikasi", 'k'), ("Menerima, walau nilai tak diubah » tetap salah", 'r'),
             ("Menaikkan nilai » tidak jujur & tidak adil", 'r'), ("Tolak dengan sopan, tetap santun", 'n'),
             ("Jelaskan dasar penilaian yang objektif", 'n')], res="Tolak dengan sopan"),
    ])

# 12 Des 2026 - YouTube: Soal CPNS Kementerian ATR/BPN lintas jabatan (VO direkam Ardi via Google AI Studio)
F['atrbpn_yt_20261212'] = dict(
    platform='yt', formasi="Kementerian ATR/BPN (Lintas Jabatan)", singkat="ATR/BPN",
    info=dict(pendidikan="Sesuai formasi di SSCASN (SLTA, D-III, D-IV/S1)",
              instansi="Kementerian ATR/BPN, Kanwil BPN & Kantor Pertanahan",
              tugas=["Pendaftaran & pengukuran bidang tanah", "Hak atas tanah & layanan pertanahan",
                     "Tata ruang & pemanfaatan ruang", "Penanganan sengketa & integritas layanan"]),
    n_buka="Halo, Sahabat Fungsional! Kali ini kita bahas soal C P N S Kementerian Agraria dan Tata Ruang, Badan Pertanahan Nasional, atau ATR B P N. "
           "Kementerian ini mengurus pertanahan dan tata ruang, mulai dari pendaftaran dan pengukuran tanah, pemberian hak atas tanah, penataan ruang, sampai penanganan sengketa pertanahan. "
           "Penempatannya bisa di kementerian pusat, kantor wilayah B P N, atau kantor pertanahan di kabupaten dan kota. "
           "Nah, di video ini ada sebelas soal teknis seputar pertanahan dan tata ruang yang akan kita bahas bareng. Siapkan kertas dan pena Anda, lalu kita mulai, ya!",
    n_tutup="Nah, itu tadi sebelas soal C P N S ATR B P N. Berapa skor Anda? Coba tulis di kolom komentar, ya. "
            "Kalau Anda ingin latihan ratusan soal C P N S ATR B P N lengkap dengan pembahasan terbaru, semuanya ada di fungsional titik id. "
            "Jangan lupa like, subscribe, dan nyalakan loncengnya, supaya Anda tidak ketinggalan soal formasi berikutnya. Sampai jumpa!",
    soals=[
 dict(cat="Hak atas Tanah",
      q="Mr. Thomas, warga negara asing yang bekerja dan berdomisili di Indonesia, ingin memiliki rumah tapak. Menurut UUPA, "
        "hak atas tanah yang dapat ia peroleh adalah ...",
      n_soal="Soal nomor satu. Mister Thomas, warga negara asing yang bekerja dan tinggal di Indonesia, ingin memiliki rumah tapak. "
             "Menurut UUPA, hak atas tanah apa yang bisa ia peroleh?",
      opts=["Hak Milik", "Hak Guna Usaha", "Hak Pakai", "Hak Milik atas nama istri WNA", "Hak Guna Bangunan perorangan"],
      ans=2, trik="Hak Milik hanya untuk WNI",
      steps=[("UUPA Pasal 21: Hak Milik hanya untuk WNI", 'k'), ("HGU & HGB » untuk WNI / badan hukum Indonesia", 'r'),
             ("Pinjam nama WNI untuk WNA » batal demi hukum", 'r'), ("WNA berkedudukan di Indonesia: Hak Pakai", 'n'),
             ("Jawaban: Hak Pakai", 'n')], res="Hak Pakai"),
 dict(cat="Hak Guna Usaha",
      q="PT Sawit Makmur mengajukan permohonan hak atas tanah negara seluas 600 hektare untuk usaha perkebunan kelapa sawit. "
        "Hak atas tanah yang tepat adalah ...",
      n_soal="Soal nomor dua. P T Sawit Makmur mengajukan permohonan hak atas tanah negara seluas enam ratus hektare untuk usaha perkebunan kelapa sawit. "
             "Hak atas tanah apa yang tepat?",
      opts=["Hak Milik", "Hak Guna Usaha", "Hak Guna Bangunan", "Hak Pakai", "Hak Sewa untuk Bangunan"],
      ans=1, trik="Pertanian/perkebunan = HGU",
      steps=[("Kata kunci: usaha perkebunan di tanah negara", 'k'), ("HGU: pertanian, perkebunan, perikanan, peternakan", 'n'),
             ("HGB » untuk mendirikan bangunan", 'r'), ("Hak Milik » tidak untuk PT biasa", 'r'),
             ("Jawaban: Hak Guna Usaha", 'n')], res="Hak Guna Usaha"),
 dict(cat="Pendaftaran Tanah",
      q="Kantor pertanahan mendaftar seluruh bidang tanah di Desa Sukamaju secara serentak dalam satu tahun anggaran atas prakarsa "
        "pemerintah. Kegiatan ini termasuk pendaftaran tanah ...",
      n_soal="Soal nomor tiga. Kantor pertanahan mendaftar seluruh bidang tanah di Desa Sukamaju secara serentak dalam satu tahun anggaran, "
             "atas prakarsa pemerintah. Kegiatan ini termasuk pendaftaran tanah jenis apa?",
      opts=["Sporadik individual", "Sporadik massal", "Sistematik", "Pemeliharaan data", "Konsolidasi tanah"],
      ans=2, trik="Serentak + prakarsa pemerintah = sistematik",
      steps=[("PP 24/1997: sistematik vs sporadik", 'k'), ("Sistematik: serentak, prakarsa pemerintah", 'n'),
             ("Sporadik » atas permintaan pemilik", 'r'), ("PTSL = contoh pendaftaran sistematik", 'n'),
             ("Jawaban: sistematik", 'n')], res="Sistematik"),
 dict(cat="Kekuatan Sertipikat",
      q="Sertipikat Hak Milik atas nama Bu Sari terbit pada 10 Maret 2020. Ia memperoleh tanah dengan itikad baik dan menguasainya "
        "secara nyata. Batas akhir pihak lain mengajukan keberatan menurut PP 24/1997 adalah ...",
      n_soal="Soal nomor empat. Sertipikat Hak Milik atas nama Bu Sari terbit pada sepuluh Maret dua ribu dua puluh. Ia memperoleh tanah itu dengan itikad baik "
             "dan menguasainya secara nyata. Menurut P P dua puluh empat tahun sembilan puluh tujuh, kapan batas akhir pihak lain mengajukan keberatan?",
      opts=["10 Maret 2021", "10 Maret 2023", "10 Maret 2025", "10 Maret 2030", "Tidak ada batas waktu"],
      ans=2, trik="Keberatan maksimal 5 tahun sejak terbit",
      steps=[("PP 24/1997 Pasal 32 ayat 2", 'k'), ("Syarat: itikad baik + dikuasai nyata", 'n'),
             ("Keberatan maksimal 5 tahun sejak sertipikat terbit", 'n'), ("10 Maret 2020 + 5 tahun = 10 Maret 2025", 'n'),
             ("Jebakan: 2030 (dikira 10 tahun)", 'r')], res="10 Maret 2025"),
 dict(cat="Pengukuran & Pemetaan",
      q="Pada peta pendaftaran berskala 1:1.000, sebuah bidang tanah berbentuk persegi panjang berukuran 5 cm x 3 cm. "
        "Luas bidang tanah sebenarnya adalah ...",
      n_soal="Soal nomor lima. Pada peta pendaftaran berskala satu banding seribu, sebuah bidang tanah berbentuk persegi panjang berukuran lima sentimeter kali tiga sentimeter. "
             "Berapa luas bidang tanah sebenarnya?",
      opts=["15 m²", "150 m²", "1.500 m²", "15.000 m²", "150.000 m²"],
      ans=2, trik="Ubah panjang dulu, baru dikalikan",
      steps=[("Skala 1:1.000 » 1 cm = 10 m", 'k'), ("5 cm » 50 m, 3 cm » 30 m", 'n'),
             ("Luas = 50 m x 30 m = 1.500 m²", 'n'), ("Jebakan: 15 cm² x 1.000 = 15.000", 'r'),
             ("Jawaban: 1.500 m²", 'n')], res="1.500 m²"),
 dict(cat="Peralihan Hak",
      q="Pak Andi menjual tanah bersertipikat Hak Milik kepada Bu Rina. Agar peralihan haknya dapat didaftarkan di kantor pertanahan, "
        "jual beli tersebut harus dibuktikan dengan ...",
      n_soal="Soal nomor enam. Pak Andi menjual tanah bersertipikat Hak Milik kepada Bu Rina. Agar peralihan haknya bisa didaftarkan di kantor pertanahan, "
             "jual beli itu harus dibuktikan dengan apa?",
      opts=["Kuitansi bermeterai", "Surat keterangan kepala desa", "Akta yang dibuat oleh PPAT", "Perjanjian di bawah tangan disaksikan RT",
            "Akta notaris biasa tentang utang piutang"],
      ans=2, trik="Peralihan hak tanah = akta PPAT",
      steps=[("PP 24/1997 Pasal 37", 'k'), ("Peralihan hak dibuktikan dengan akta PPAT", 'n'),
             ("Kuitansi/surat desa » tidak cukup untuk pendaftaran", 'r'), ("PPAT = pejabat pembuat akta tanah", 'n'),
             ("Jawaban: akta PPAT", 'n')], res="Akta PPAT"),
 dict(cat="Asas Pendaftaran Tanah",
      q="Setiap ada jual beli, pewarisan, atau pemecahan bidang, kantor pertanahan wajib mencatat perubahannya agar data selalu "
        "sesuai kenyataan di lapangan. Hal ini mencerminkan asas pendaftaran tanah ...",
      n_soal="Soal nomor tujuh. Setiap ada jual beli, pewarisan, atau pemecahan bidang, kantor pertanahan wajib mencatat perubahannya, supaya data selalu "
             "sesuai dengan kenyataan di lapangan. Hal ini mencerminkan asas pendaftaran tanah yang mana?",
      opts=["Sederhana", "Aman", "Terjangkau", "Mutakhir", "Terbuka"],
      ans=3, trik="Data selalu diperbarui = mutakhir",
      steps=[("PP 24/1997 Pasal 2: 5 asas", 'k'), ("Sederhana, aman, terjangkau, mutakhir, terbuka", 'n'),
             ("Mutakhir: data dipelihara & sesuai kenyataan", 'n'), ("Terbuka » data bisa diketahui masyarakat", 'r'),
             ("Jawaban: mutakhir", 'n')], res="Mutakhir"),
 dict(cat="Pemanfaatan Ruang",
      q="Sebuah perusahaan akan membangun gudang logistik. Sebelum mengurus perizinan berusaha, perusahaan wajib memastikan rencana "
        "lokasinya sesuai rencana tata ruang melalui ...",
      n_soal="Soal nomor delapan. Sebuah perusahaan akan membangun gudang logistik. Sebelum mengurus perizinan berusaha, perusahaan wajib memastikan rencana lokasinya "
             "sesuai dengan rencana tata ruang. Dokumen apa yang dimaksud?",
      opts=["Sertipikat Laik Fungsi", "Kesesuaian Kegiatan Pemanfaatan Ruang (KKPR)", "Izin Mendirikan Bangunan lama",
            "Surat Keterangan Domisili Usaha", "Analisis dampak lalu lintas"],
      ans=1, trik="Cocokkan lokasi dengan tata ruang = KKPR",
      steps=[("Kata kunci: kesesuaian lokasi dengan tata ruang", 'k'), ("Dokumennya: KKPR", 'n'),
             ("KKPR jadi syarat awal perizinan berusaha", 'n'), ("SLF » setelah bangunan jadi", 'r'),
             ("Jawaban: KKPR", 'n')], res="KKPR"),
 dict(cat="Sengketa Batas Tanah",
      q="Dua warga bertetangga datang ke kantor pertanahan karena berselisih soal batas tanah mereka; patok lama sudah hilang. "
        "Sebagai petugas, langkah paling tepat ...",
      n_soal="Soal nomor sembilan. Dua warga bertetangga datang ke kantor pertanahan karena berselisih soal batas tanah mereka, dan patok lamanya sudah hilang. "
             "Sebagai petugas, langkah apa yang paling tepat?",
      opts=["Memenangkan warga yang datang lebih dulu", "Menyuruh mereka langsung menggugat ke pengadilan",
            "Memfasilitasi mediasi, mencocokkan data fisik dan yuridis, lalu pengukuran ulang yang disaksikan kedua pihak", "Memasang patok baru sesuai keinginan salah satu pihak",
            "Menolak karena bukan urusan kantor pertanahan"],
      ans=2, scores=[1, 2, 5, 1, 1], trik="Mediasi + cek data + ukur bersama",
      steps=[("Sengketa batas bisa ditangani lewat mediasi", 'k'), ("Memihak salah satu pihak » tidak netral", 'r'),
             ("Langsung ke pengadilan » mediasi belum dicoba", 'r'), ("Cek data fisik & yuridis di buku tanah", 'n'),
             ("Ukur ulang disaksikan kedua pihak", 'n')], res="Mediasi & ukur ulang"),
 dict(cat="Integritas Layanan",
      q="Seorang pemohon menyelipkan amplop berisi uang di map berkasnya dan meminta sertipikatnya didahulukan melampaui antrean. "
        "Sikap Anda ...",
      n_soal="Soal nomor sepuluh. Seorang pemohon menyelipkan amplop berisi uang di map berkasnya, dan meminta sertipikatnya didahulukan melampaui antrean. "
             "Bagaimana sikap Anda?",
      opts=["Menerima karena tidak diminta", "Menerima lalu memasukkan ke kotak amal kantor",
            "Mengembalikan amplop dengan sopan, menjelaskan layanan sesuai urutan, dan melapor bila dipaksa", "Memproses lebih cepat tanpa menerima uang",
            "Memarahi pemohon di depan umum"],
      ans=2, scores=[1, 2, 5, 2, 2], trik="Tolak, layani sesuai antrean",
      steps=[("Uang untuk mempercepat layanan = suap/gratifikasi", 'k'), ("Diterima lalu disumbangkan » tetap menerima", 'r'),
             ("Mendahulukan » tidak adil bagi pemohon lain", 'r'), ("Kembalikan dengan sopan & tegas", 'n'),
             ("Laporkan bila ada tekanan", 'n')], res="Tolak dengan sopan"),
 dict(cat="Sertipikat Elektronik",
      q="Seorang warga cemas karena sertipikat tanahnya kini berbentuk elektronik dan ia khawatir tidak sah di pengadilan. "
        "Penjelasan paling tepat dari petugas ...",
      n_soal="Soal nomor sebelas. Seorang warga cemas karena sertipikat tanahnya kini berbentuk elektronik, dan ia khawatir tidak sah di pengadilan. "
             "Penjelasan apa yang paling tepat dari petugas?",
      opts=["Membenarkan bahwa sertipikat elektronik belum sah", "Menyarankan tetap menyimpan fotokopi sertipikat lama sebagai bukti utama",
            "Menjelaskan sertipikat elektronik dan hasil cetaknya sah sebagai alat bukti, lalu menunjukkan cara mengeceknya", "Menyuruh warga bertanya ke pengacara",
            "Mengatakan semua sertipikat lama otomatis hangus"],
      ans=2, scores=[1, 2, 5, 2, 1], trik="Edukasi: sah + cara cek",
      steps=[("Sertipikat elektronik diatur Permen ATR/BPN", 'k'), ("Dokumen elektronik & cetaknya = alat bukti sah", 'n'),
             ("Membenarkan kekhawatiran » informasi keliru", 'r'), ("Sertipikat lama tidak otomatis hangus", 'r'),
             ("Edukasi + tunjukkan cara cek keaslian", 'n')], res="Sah, jelaskan cara cek"),
    ])

def _pindah_kunci(cfg, peta):
    """Pindahkan opsi benar ke posisi baru (indeks soal -> indeks opsi) agar kunci jawaban tersebar."""
    for qi, t in peta.items():
        s = cfg['soals'][qi]; a = s['ans']
        s['opts'].insert(t, s['opts'].pop(a))
        if 'scores' in s: s['scores'].insert(t, s['scores'].pop(a))
        s['ans'] = t

_pindah_kunci(F['atrbpn_yt_20261212'], {0: 0, 2: 3, 5: 4, 8: 1, 9: 3, 10: 0})
