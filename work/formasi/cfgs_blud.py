# -*- coding: utf-8 -*-
"""Video INFO REKRUTMEN + LATIHAN SOAL (non-CPNS), dirender oleh blud.py. Satu entri = satu video YouTube 16:9.

Kunci entri:
  label, badge : teks pil kiri atas (label maks ±30 karakter)
  adegan : daftar adegan info, tiap adegan dict(chapter, kicker, title, vo, kind, ...)
           kind='open'  -> items[0] = pil kuning, items[1:] = baris teks (baris terakhir abu-abu)
           kind='list'  -> items (awali '!' untuk ikon peringatan kuning), maks ±6 baris
           kind='table' -> cols[3], rows[[jabatan, pendidikan, jumlah], ...] maks 10 baris
           kind='stat'  -> items (jadwal) + stat=dict(at, top, big1, l1, big2, l2, badge, note)
  soals  : format sama dengan cfgs_formasi.py (n_soal = teks soal versi VO)
  n_tutup, cta_title, cta_items[4], cta_footer, sumber
"""
B = {}

# 8 Des 2026 - YouTube: Rekrutmen Pegawai BLUD RSUD Kawali Gelombang III 2026 (naskah: Claude Doc "Naskah YouTube: Rekrutmen Pegawai BLUD RSUD Kawali")
B['blud_rsud_kawali_yt_20261208'] = dict(
    label="REKRUTMEN BLUD RSUD KAWALI", badge="2026",
    adegan=[
 dict(kind='open', chapter="Rekrutmen BLUD RSUD Kawali Gelombang III", kicker="INFO REKRUTMEN · RSUD KAWALI CIAMIS",
      title="Rekrutmen Pegawai BLUD",
      items=["Gelombang III 2026 · 21 jabatan · 58 orang", "Formasi » Syarat » Hasil Administrasi » Latihan Soal", "Sumber: rekrutmen.rsudkawali.com"],
      vo="Halo, Sahabat Fungsional! RSUD Kawali, Kabupaten Ciamis, membuka rekrutmen pegawai BLUD gelombang ketiga tahun dua ribu dua puluh enam. "
         "Ada lima puluh delapan kebutuhan pegawai, dari dokter sampai operator layanan. Di video ini kita bahas formasinya, syarat, hasil seleksi administrasi, "
         "jadwal seleksi kompetensi, lalu kita latihan enam soal. Simak sampai habis, ya!"),
 dict(kind='list', chapter="Apa Itu Pegawai BLUD", kicker="KENALI STATUSNYA", title="Apa itu pegawai BLUD?",
      items=["Pegawai BLUD = perjanjian kerja dengan RSUD", "Bukan PNS, bukan PPPK", "Seleksi oleh panitia RSUD, bukan SSCASN"],
      vo="Sebelum masuk ke formasi, kenali dulu statusnya. Pegawai BLUD adalah pegawai rumah sakit daerah yang direkrut langsung oleh rumah sakit dengan perjanjian kerja. "
         "Statusnya bukan PNS dan bukan PPPK. Jadi seleksinya diselenggarakan panitia RSUD sendiri, bukan lewat portal S S C A S N."),
 dict(kind='table', chapter="Formasi Tenaga Kesehatan", kicker="45 DARI 58 KEBUTUHAN", title="Formasi tenaga kesehatan",
      cols=["Jabatan", "Pendidikan", "Orang"],
      rows=[["Perawat Terampil", "D3 Keperawatan", 22], ["Bidan Terampil (P)", "D3 Kebidanan", 9],
            ["Dokter Ahli Pertama", "S1 Profesi Dokter", 4], ["Apoteker Ahli Pertama", "S1 Profesi Apoteker", 2],
            ["Asisten Apoteker Terampil", "D3 Farmasi", 2], ["Perekam Medis Terampil", "D3 Rekam Medis & Info. Kesehatan", 2],
            ["Psikologi Klinis Ahli Pertama", "S1 Profesi Psikologi Klinis", 1], ["Penata Anestesi Ahli Pertama", "S1/D4 Kep. Anestesiologi", 1],
            ["Terapis Gigi & Mulut Terampil", "D3 Kesehatan/Keperawatan Gigi", 1], ["Pranata Lab. Kesehatan Terampil", "D3 Teknologi Lab. Medik", 1]],
      vo="Dari lima puluh delapan kebutuhan, empat puluh lima di antaranya tenaga kesehatan. Kuota terbesar untuk perawat terampil lulusan D3 keperawatan, "
         "sebanyak dua puluh dua orang, lalu bidan terampil lulusan D3 kebidanan, sembilan orang, khusus perempuan. Ada juga dokter ahli pertama empat orang, "
         "apoteker dua orang, asisten apoteker dua orang, perekam medis dua orang, serta psikolog klinis, penata anestesi, terapis gigi dan mulut, "
         "dan pranata laboratorium, masing-masing satu orang."),
 dict(kind='list', chapter="Formasi Teknis & Operasional", kicker="13 KEBUTUHAN", title="Formasi teknis & operasional",
      items=["SMA/SMK: Laundry 2 · CSSD 2 · Gizi 2 · IPAL 1 · Kasir 1 · Casemix 1",
             "D3: Pengelola Layanan Kesehatan 2 · Pengelola BMD 1",
             "S1 Akuntansi: Penelaah Teknis Kebijakan (Pajak) 1", "!Beberapa formasi khusus laki-laki atau perempuan"],
      vo="Tiga belas kebutuhan lainnya untuk tenaga teknis dan operasional. Lulusan S M A atau S M K juga bisa ikut, misalnya operator laundry, operator C S S D, "
         "operator instalasi gizi, operator I P A L, kasir, dan admin casemix. Ada juga pengelola layanan kesehatan, pengelola barang milik daerah lulusan D3, "
         "serta penelaah teknis kebijakan bidang perpajakan untuk lulusan S1 akuntansi."),
 dict(kind='list', chapter="Syarat & Berkas", kicker="SYARAT UMUM", title="Syarat & berkas",
      items=["Usia 18-35 tahun saat mendaftar", "Ijazah & transkrip sesuai jabatan", "STR aktif (tenaga kesehatan)",
             "Surat sehat dokter fasilitas pemerintah", "!Laundry & CSSD: pengalaman min. 1 tahun",
             "Berkas PDF berwarna · foto 4x6 latar merah · SKCK"],
      vo="Syarat umumnya: usia delapan belas sampai tiga puluh lima tahun saat mendaftar, ijazah dan transkrip sesuai jabatan, dan surat sehat dari dokter di fasilitas pemerintah. "
         "Tenaga kesehatan wajib punya S T R yang masih berlaku. Khusus operator laundry dan C S S D, wajib berpengalaman minimal satu tahun. "
         "Berkasnya antara lain surat lamaran bermeterai, daftar riwayat hidup, pas foto empat kali enam latar merah, S K C K, dan surat pernyataan, "
         "semuanya dipindai berwarna dalam format P D F."),
 dict(kind='stat', chapter="Jadwal & Hasil Seleksi Administrasi", kicker="JADWAL & HASIL", title="Jadwal & hasil administrasi",
      items=["Pendaftaran: 16-18 Nov 2026 (online)", "Verifikasi berkas: 19-26 Nov", "Hasil administrasi: 30 Nov · Sanggah: 1 Des",
             "Seleksi kompetensi: 7-10 Des 2026"],
      stat=dict(at=12.0, top="HASIL SELEKSI ADMINISTRASI AWAL", big1="613", l1="pelamar", big2="201", l2="lolos (32,79%)",
                badge="±67% gugur di administrasi", note="Sumber: Lintas Priangan, 5 Des 2026"),
      vo="Pendaftaran gelombang ketiga sudah ditutup. Pendaftaran berlangsung enam belas sampai delapan belas November, secara online lewat portal rekrutmen RSUD Kawali. "
         "Hasilnya cukup ketat. Dari enam ratus tiga belas pelamar, hanya dua ratus satu orang yang lolos seleksi administrasi awal. "
         "Artinya, sekitar enam puluh tujuh persen pelamar gugur sebelum ujian. Peserta yang lolos mengikuti seleksi kompetensi pada tujuh sampai sepuluh Desember."),
 dict(kind='list', chapter="Tips untuk Gelombang Berikutnya", kicker="PELAJARAN PENTING", title="Agar tidak gugur di berkas",
      items=["!Penyebab gugur: pendidikan tidak sesuai · berkas kurang · salah unggah",
             "Siapkan berkas sejak sekarang", "Cek ralat pengumuman sebelum pilih jabatan", "Gelombang II: tes pakai CBT » latih kemampuan ujian"],
      vo="Pelajaran pentingnya: gugur di administrasi itu sering terjadi karena hal kecil. Kualifikasi pendidikan tidak sesuai, berkas tidak lengkap, atau salah unggah. "
         "Tahun ini RSUD Kawali sudah membuka tiga gelombang. Jadi, siapkan berkas dari sekarang, cek ralat pengumuman sebelum memilih jabatan, dan latih kemampuan ujianmu. "
         "Pada gelombang kedua, tes seleksinya memakai sistem C B T berbasis komputer. Yuk, kita latihan!"),
    ],
    soals=[
 dict(cat="Keselamatan Pasien",
      q="Sebelum memberi obat, cara paling tepat mengidentifikasi pasien adalah ...",
      n_soal="Sebelum memberi obat, cara paling tepat mengidentifikasi pasien adalah apa?",
      opts=["Menanyakan nomor kamar pasien", "Melihat diagnosis di papan tempat tidur",
            "Mencocokkan min. 2 identitas: nama + tgl lahir/No. RM", "Memanggil nama pasien saja", "Bertanya kepada keluarga yang menunggu"],
      ans=2, trik="Kamar bisa pindah, identitas tidak",
      steps=[("Identifikasi pasien = sasaran keselamatan ke-1", 'k'), ("Wajib minimal 2 identitas", 'n'),
             ("Nomor kamar/bed bukan identitas", 'r'), ("Nama saja bisa sama dengan pasien lain", 'r'),
             ("Cocokkan dengan gelang & rekam medis", 'n')], res="Minimal 2 identitas"),
 dict(cat="Kebersihan Tangan",
      q="Menurut 5 momen kebersihan tangan, berikut yang BUKAN termasuk momen wajib cuci tangan adalah ...",
      n_soal="Menurut lima momen kebersihan tangan, berikut yang bukan termasuk momen wajib cuci tangan adalah?",
      opts=["Sebelum kontak dengan pasien", "Sebelum tindakan aseptik", "Setelah terpapar cairan tubuh pasien",
            "Setelah kontak dengan lingkungan pasien", "Sebelum masuk ruang administrasi kantor"],
      ans=4, trik="Hafal 2 sebelum + 3 setelah",
      steps=[("5 momen: 2 sebelum, 3 setelah", 'k'), ("Sebelum: kontak pasien & tindakan aseptik", 'n'),
             ("Setelah: cairan tubuh, pasien, lingkungan", 'n'), ("Opsi A-D semuanya termasuk", 'r'),
             ("Ruang administrasi bukan momen wajib", 'n')], res="Ruang administrasi"),
 dict(cat="Pengelolaan Limbah",
      q="Jarum suntik bekas pakai di ruang perawatan harus dibuang ke ...",
      n_soal="Jarum suntik bekas pakai di ruang perawatan harus dibuang ke mana?",
      opts=["Kantong plastik hitam", "Kantong plastik kuning biasa", "Wadah benda tajam tahan tusuk (safety box)",
            "Tempat sampah umum setelah ditutup kembali", "Wastafel ruang tindakan"],
      ans=2, trik="Tajam = wadah tahan tusuk",
      steps=[("Jarum = limbah infeksius benda tajam", 'k'), ("Kantong hitam = limbah non-infeksius", 'r'),
             ("Kantong kuning bisa tertembus jarum", 'n'), ("Menutup kembali jarum » risiko tertusuk", 'r'),
             ("Benda tajam » safety box", 'n')], res="Safety box"),
 dict(cat="Hitungan Tetesan Infus",
      q="Pasien mendapat cairan infus 500 ml yang harus habis dalam 4 jam. Faktor tetes set infus 20 tetes/ml. Tetesan per menit yang tepat adalah ...",
      n_soal="Pasien mendapat cairan infus lima ratus mililiter yang harus habis dalam empat jam. Faktor tetes set infus dua puluh tetes per mililiter. "
             "Berapa tetesan per menit yang tepat?",
      opts=["21 tetes/menit", "42 tetes/menit", "63 tetes/menit", "83 tetes/menit", "125 tetes/menit"],
      ans=1, trik="Jam ubah ke menit dulu",
      steps=[("Rumus: volume x faktor tetes : menit", 'k'), ("500 x 20 = 10.000 tetes", 'n'),
             ("4 jam = 240 menit", 'n'), ("10.000 : 240 = 41,7 » dibulatkan 42", 'n'),
             ("Jebakan: 500 : 4 = 125 (itu ml/jam)", 'r')], res="42 tetes/menit"),
 dict(cat="Pelayanan Pasien",
      q="Keluarga pasien marah di depan loket karena sudah menunggu 2 jam dan belum dipanggil. Ia mengancam akan mengunggah keluhannya "
        "ke media sosial. Sikap Anda yang paling tepat ...",
      n_soal="Keluarga pasien marah di depan loket karena sudah menunggu dua jam dan belum dipanggil. Ia mengancam akan mengunggah keluhannya "
             "ke media sosial. Sikap Anda yang paling tepat adalah?",
      opts=["Meminta satpam membawanya keluar", "Menjelaskan bahwa semua pasien juga menunggu lama",
            "Mendengarkan, minta maaf, cek antreannya, beri kepastian", "Mendahulukan pasien tersebut agar tidak ribut",
            "Menyarankan ia menulis di kotak saran saja"],
      ans=2, scores=[1, 2, 5, 3, 2], trik="Empati dulu, solusi kemudian",
      steps=[("Kunci: redakan emosi + selesaikan masalah", 'k'), ("Mengusir » masalah tidak selesai", 'r'),
             ("Mendahulukan » tidak adil bagi antrean lain", 'r'), ("Dengar, minta maaf, cek, beri kepastian", 'n'),
             ("Bila perlu, teruskan ke unit pengaduan", 'n')], res="Empati + kepastian"),
 dict(cat="Kerahasiaan Rekam Medis",
      q="Seseorang menelepon, mengaku saudara pasien, dan meminta penjelasan diagnosis pasien. Tindakan yang paling tepat adalah ...",
      n_soal="Seseorang menelepon, mengaku saudara pasien, dan meminta penjelasan diagnosis pasien. Tindakan yang paling tepat adalah?",
      opts=["Memberikan diagnosis karena ia keluarga", "Memberikan sebagian informasi saja", "Menutup telepon tanpa penjelasan",
            "Menolak sopan & jelaskan prosedur izin pasien", "Meminta ia menebak diagnosisnya"],
      ans=3, trik="Rahasia pasien = izin pasien",
      steps=[("Isi rekam medis bersifat rahasia", 'k'), ("Identitas penelepon tidak bisa dipastikan", 'n'),
             ("Memberi sebagian tetap membuka rahasia", 'r'), ("Menutup telepon » pelayanan buruk", 'r'),
             ("Tolak sopan + arahkan ke prosedur resmi", 'n')], res="Tolak sopan + prosedur"),
    ],
    n_tutup="Berapa skor kamu dari enam soal tadi? Tulis di kolom komentar, ya. Untuk peserta yang sedang ikut seleksi kompetensi, semoga lancar! "
            "Mau latihan ratusan soal lengkap dengan pembahasan terbaru, untuk tes CPNS, PPPK, sampai rekrutmen rumah sakit? Dapatkan di fungsional titik id. "
            "Jangan lupa like, subscribe, dan nyalakan lonceng supaya tidak ketinggalan info rekrutmen berikutnya!",
    cta_title="Mau latihan soal lebih banyak?",
    cta_items=["Ratusan soal CPNS, PPPK & RS", "Pembahasan lengkap & terbaru", "Tryout CAT seperti ujian asli", "Update info rekrutmen terbaru"],
    cta_footer="Like, subscribe & nyalakan lonceng untuk info rekrutmen berikutnya!",
    sumber="Sumber: rekrutmen.rsudkawali.com · Lintas Priangan",
)

# 10 Des 2026 - YouTube: Rekrutmen Pegawai BLUD RSUD Tanah Abang (versi persiapan; pola rekrutmen 2025, belum ada pengumuman Des 2026 yang bisa diverifikasi)
B['blud_rsud_tanahabang_yt_20261210'] = dict(
    label="REKRUTMEN BLUD RSUD TANAH ABANG", badge="INFO",
    adegan=[
 dict(kind='open', chapter="Rekrutmen BLUD RSUD Tanah Abang", kicker="INFO & PERSIAPAN · JAKARTA PUSAT",
      title="Rekrutmen BLUD RSUD Tanah Abang",
      items=["Formasi · Syarat · Latihan Soal", "Rangkuman pola rekrutmen 2025", "Info resmi: Instagram @rsudtanahabang"],
      vo="Halo, Sahabat Fungsional! RSUD Tanah Abang di Jakarta Pusat beberapa kali membuka rekrutmen pegawai BLUD. "
         "Di video ini kita rangkum formasi dan syarat dari rekrutmen sebelumnya, supaya kamu siap saat pembukaan berikutnya. "
         "Setelah itu kita latihan delapan soal. Simak sampai habis, ya!"),
 dict(kind='list', chapter="Kenali RSUD Tanah Abang & Status BLUD", kicker="KENALI DULU", title="RSUD Tanah Abang & status BLUD",
      items=["RSUD kelas D · Jl. KH. Mas Mansyur No. 30, Jakarta Pusat", "Pegawai BLUD = perjanjian kerja dengan RSUD",
             "Bukan PNS, bukan PPPK", "!Beda dengan PJLP (tenaga kebersihan/keamanan)"],
      vo="RSUD Tanah Abang adalah rumah sakit umum daerah kelas D di Jalan K H Mas Mansyur, Jakarta Pusat. "
         "Pegawai BLUD direkrut langsung oleh rumah sakit dengan perjanjian kerja, jadi statusnya bukan PNS dan bukan PPPK. "
         "Bedakan juga dengan lowongan P J L P, seperti petugas kebersihan dan keamanan, yang skemanya berbeda."),
 dict(kind='list', chapter="Formasi yang Pernah Dibuka", kicker="REKRUTMEN 2025", title="Formasi yang pernah dibuka",
      items=["Apr 2025: Bidan · Perawat · K3RS · Asisten Apoteker · Perekam Medis", "Apr 2025: Pengolah Data IT · Tata Boga",
             "Sep 2025: Dokter Umum · Staf Legal", "Des 2025: Perawat · K3RS (BLUD)", "!Perawat & K3RS muncul berulang"],
      vo="Sepanjang dua ribu dua puluh lima, RSUD Tanah Abang membuka rekrutmen beberapa kali. Pada April, formasinya bidan, perawat, K3RS, asisten apoteker, "
         "perekam medis, pengolah data I T, dan tata boga. Pada September, dokter umum dan staf legal. Pada Desember, perawat dan K3RS. "
         "Perhatikan, perawat dan K3RS muncul berulang kali."),
 dict(kind='list', chapter="Syarat Umum", kicker="SYARAT UMUM", title="Syarat umum yang selalu muncul",
      items=["WNI, memiliki KTP", "Usia maksimal 35 tahun", "IPK minimal 3,00", "Akreditasi kampus minimal B",
             "Pas foto berwarna latar merah", "Surat lamaran sesuai format RSUD + NPWP"],
      vo="Syarat umumnya hampir selalu sama: warga negara Indonesia dengan K T P, usia maksimal tiga puluh lima tahun, I P K minimal tiga koma nol nol, "
         "dan akreditasi perguruan tinggi minimal B. Siapkan juga pas foto berwarna latar merah, surat lamaran sesuai format rumah sakit, dan N P W P."),
 dict(kind='list', chapter="Syarat Khusus Tenaga Kesehatan", kicker="SYARAT KHUSUS", title="Syarat khusus tenaga kesehatan",
      items=["Perawat: D3 Keperawatan · STR · BTCLS aktif", "Perawat: diutamakan pengalaman kamar operasi",
             "Bidan: D3 Kebidanan · STR · sertifikat APN · 1 thn pengalaman", "K3RS: S1 Kesehatan Masyarakat peminatan K3",
             "Dokter Umum: profesi dokter · STR · siap urus SIP"],
      vo="Untuk perawat, syaratnya D3 keperawatan, S T R yang masih berlaku, dan sertifikat B T C L S yang aktif. Pengalaman di kamar operasi menjadi nilai tambah. "
         "Bidan membutuhkan D3 kebidanan, S T R, sertifikat A P N, dan pengalaman satu tahun. K3RS untuk lulusan S1 kesehatan masyarakat peminatan K3. "
         "Dokter umum wajib punya S T R dan siap mengurus S I P."),
 dict(kind='list', chapter="Tips Persiapan", kicker="SIAP SEBELUM DIBUKA", title="Tips persiapan",
      items=["Pantau Instagram @rsudtanahabang", "Pastikan STR, BTCLS, APN masih berlaku", "Cek IPK & akreditasi kampus sejak awal",
             "Siapkan berkas digital dari sekarang", "!Pendaftaran biasanya singkat, hanya beberapa hari"],
      vo="Tipsnya: pantau Instagram resmi RSUD Tanah Abang, karena pengumuman biasanya muncul di sana. Pastikan S T R dan sertifikat seperti B T C L S atau A P N masih berlaku. "
         "Cek I P K dan akreditasi kampusmu, dan siapkan berkas digital dari sekarang. Masa pendaftarannya sering hanya beberapa hari. Yuk, kita latihan!"),
    ],
    soals=[
 dict(cat="Bantuan Hidup Dasar",
      q="Saat melakukan RJP pada pasien dewasa dengan satu penolong, perbandingan kompresi dada dan ventilasi yang benar adalah ...",
      n_soal="Saat melakukan R J P pada pasien dewasa dengan satu penolong, perbandingan kompresi dada dan ventilasi yang benar adalah?",
      opts=["15 : 1", "15 : 2", "30 : 2", "30 : 1", "5 : 1"],
      ans=2, trik="Dewasa = 30 : 2",
      steps=[("RJP dewasa: 30 kompresi : 2 ventilasi", 'k'), ("Kecepatan 100-120 kali per menit", 'n'),
             ("Jebakan: 15 : 2 = bayi/anak, 2 penolong", 'r'), ("5 : 1 » panduan lama, tidak dipakai", 'r'),
             ("Jawaban: 30 : 2", 'n')], res="30 : 2"),
 dict(cat="K3RS - APAR",
      q="Terjadi kebakaran kecil di ruang perawatan. Saat menggunakan APAR, langkah PERTAMA yang dilakukan adalah ...",
      n_soal="Terjadi kebakaran kecil di ruang perawatan. Saat menggunakan APAR, langkah pertama yang dilakukan adalah?",
      opts=["Menarik pin pengaman", "Menekan tuas sekuat mungkin", "Mengarahkan selang ke puncak api",
            "Menyapukan semprotan ke kiri-kanan", "Mengocok tabung selama 1 menit"],
      ans=0, trik="Ingat PASS: Pull, Aim, Squeeze, Sweep",
      steps=[("Urutan PASS", 'k'), ("1. Pull: tarik pin pengaman", 'n'), ("2. Aim: arahkan ke PANGKAL api", 'n'),
             ("Jebakan: arahkan ke puncak api", 'r'), ("3. Squeeze tuas » 4. Sweep kiri-kanan", 'n')], res="Tarik pin"),
 dict(cat="Kode Darurat RS",
      q="Pengeras suara rumah sakit mengumumkan \"Code Blue\" di ruang rawat inap. Kode ini menandakan ...",
      n_soal="Pengeras suara rumah sakit mengumumkan kode biru, atau Code Blue, di ruang rawat inap. Kode ini menandakan apa?",
      opts=["Terjadi kebakaran", "Ada ancaman bom", "Ada penculikan bayi", "Pasien henti jantung atau henti napas",
            "Tumpahan bahan berbahaya"],
      ans=3, trik="Blue = jantung/napas, Red = api",
      steps=[("Code Blue = kegawatan henti jantung/napas", 'k'), ("Tim code blue datang untuk resusitasi", 'n'),
             ("Jebakan: kebakaran = Code Red", 'r'), ("Penculikan bayi & ancaman bom punya kode lain", 'n'),
             ("Jawaban: henti jantung/napas", 'n')], res="Henti jantung/napas"),
 dict(cat="Kebidanan - APN",
      q="Pada manajemen aktif kala III, setelah memastikan tidak ada janin kedua, tindakan pertama yang dilakukan bidan adalah ...",
      n_soal="Pada manajemen aktif kala tiga, setelah memastikan tidak ada janin kedua, tindakan pertama yang dilakukan bidan adalah?",
      opts=["Menarik tali pusat sekuat-kuatnya", "Suntik oksitosin 10 IU IM dalam 1 menit setelah bayi lahir",
            "Menunggu plasenta lahir spontan 1 jam", "Melakukan masase fundus sebelum plasenta lahir",
            "Memberi infus cairan secara cepat"],
      ans=1, trik="Kala III: oksitosin dulu, 1 menit",
      steps=[("MAK III: 3 langkah utama", 'k'), ("1. Oksitosin 10 IU IM, 1 menit setelah lahir", 'n'),
             ("2. Penegangan tali pusat terkendali", 'n'), ("Jebakan: tarik tali pusat sekuat-kuatnya", 'r'),
             ("3. Masase fundus SETELAH plasenta lahir", 'r')], res="Oksitosin 10 IU IM"),
 dict(cat="Triase IGD",
      q="Pasien datang ke IGD dengan sesak napas berat, bibir kebiruan, dan napas berbunyi ngorok. Label triase yang tepat adalah ...",
      n_soal="Pasien datang ke I G D dengan sesak napas berat, bibir kebiruan, dan napas berbunyi ngorok. Label triase yang tepat adalah?",
      opts=["Hijau", "Kuning", "Hitam", "Putih", "Merah"],
      ans=4, trik="Ancam jalan napas = merah",
      steps=[("Prioritas: Airway, Breathing, Circulation", 'k'), ("Ngorok + kebiruan = gangguan jalan napas", 'n'),
             ("Mengancam nyawa, perlu segera » MERAH", 'n'), ("Kuning » gawat tapi masih stabil", 'r'),
             ("Hitam » meninggal, hijau » ringan", 'r')], res="Merah"),
 dict(cat="Hitungan Dosis Obat",
      q="Anak 18 kg diresepkan parasetamol 10 mg/kgBB. Sediaan sirup 120 mg/5 ml. Volume sirup yang diberikan adalah ...",
      n_soal="Anak dengan berat delapan belas kilogram diresepkan parasetamol sepuluh miligram per kilogram berat badan. "
             "Sediaan sirupnya seratus dua puluh miligram per lima mililiter. Berapa volume sirup yang diberikan?",
      opts=["1,5 ml", "6 ml", "7,5 ml", "9 ml", "12 ml"],
      ans=2, trik="Dosis dulu, baru ubah ke ml",
      steps=[("Dosis = 10 mg x 18 kg = 180 mg", 'k'), ("Sirup: 120 mg dalam 5 ml", 'n'),
             ("Volume = 180 : 120 x 5 ml", 'n'), ("= 1,5 x 5 = 7,5 ml", 'n'),
             ("Jebakan: 1,5 ml (lupa dikali 5 ml)", 'r')], res="7,5 ml"),
 dict(cat="Pencegahan Infeksi - APD",
      q="Setelah merawat pasien infeksius, petugas melepas APD (gaun, masker, kacamata, sarung tangan). APD yang dilepas PERTAMA adalah ...",
      n_soal="Setelah merawat pasien infeksius, petugas melepas A P D, yaitu gaun, masker, kacamata, dan sarung tangan. A P D yang dilepas pertama adalah?",
      opts=["Sarung tangan", "Masker", "Kacamata pelindung", "Gaun", "Penutup kepala"],
      ans=0, trik="Paling kotor dilepas duluan",
      steps=[("Prinsip: yang paling terkontaminasi dulu", 'k'), ("Sarung tangan = paling kotor » pertama", 'n'),
             ("Lalu kacamata, gaun", 'n'), ("Jebakan: masker dulu » tangan masih kotor", 'r'),
             ("Masker terakhir, lalu cuci tangan", 'n')], res="Sarung tangan"),
 dict(cat="Etika & Privasi Pasien",
      q="Anda melihat rekan kerja mengunggah foto pasien yang sedang dirawat ke media sosial pribadinya. Sikap Anda yang paling tepat ...",
      n_soal="Anda melihat rekan kerja mengunggah foto pasien yang sedang dirawat ke media sosial pribadinya. Sikap Anda yang paling tepat adalah?",
      opts=["Membiarkan karena wajah pasien tidak jelas", "Ikut memberi komentar agar tidak canggung",
            "Langsung melapor ke polisi", "Menegur, minta dihapus, laporkan sesuai prosedur RS",
            "Menyebarkan tangkapan layarnya ke grup kantor"],
      ans=3, scores=[1, 1, 2, 5, 1], trik="Privasi pasien: hentikan, hapus, laporkan",
      steps=[("Foto pasien = data pribadi & rahasia", 'k'), ("Membiarkan » pelanggaran terus terjadi", 'r'),
             ("Sebar tangkapan layar » memperluas pelanggaran", 'r'), ("Tegur langsung & minta dihapus", 'n'),
             ("Laporkan ke atasan sesuai prosedur RS", 'n')], res="Tegur, hapus, laporkan"),
    ],
    n_tutup="Berapa skor kamu dari delapan soal tadi? Tulis di kolom komentar, ya. Mau latihan ratusan soal lengkap dengan pembahasan terbaru, "
            "untuk tes CPNS, PPPK, sampai rekrutmen rumah sakit? Dapatkan di fungsional titik id. "
            "Jangan lupa like, subscribe, dan nyalakan lonceng supaya tidak ketinggalan info rekrutmen berikutnya!",
    cta_title="Mau latihan soal lebih banyak?",
    cta_items=["Ratusan soal CPNS, PPPK & RS", "Pembahasan lengkap & terbaru", "Tryout CAT seperti ujian asli", "Update info rekrutmen terbaru"],
    cta_footer="Like, subscribe & nyalakan lonceng untuk info rekrutmen berikutnya!",
    sumber="Rangkuman rekrutmen 2025 · info resmi: @rsudtanahabang",
)
