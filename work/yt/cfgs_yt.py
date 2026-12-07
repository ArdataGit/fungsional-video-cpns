# -*- coding: utf-8 -*-
"""Isi video YouTube panjang (16:9). Satu entri = satu video, minimal 10 menit (±1 menit per soal -> 10-12 soal).

Kunci entri:
  label  : pil kiri atas, mis. "TIU CPNS 2026" / "TWK CPNS 2026" / "TKP CPNS 2026" / "SKD CPNS 2026"
  badge  : pil kuning di sebelahnya, mis. "HOTS" (boleh None)
  sub    : pil navy di intro
  judul  : judul besar di intro (maks ±20 karakter)
  soals  : daftar soal; tiap soal:
     cat   : nama sub materi (untuk chapter & daftar topik)
     q     : teks soal
     opts  : 5 opsi (A-E)
     ans   : indeks jawaban 0-4
     trik  : trik cepat (maks ±40 karakter)
     steps : 5 langkah [(teks, jenis)], jenis 'n' biasa, 'k' kunci (kuning), 'r' jebakan (merah); maks ±50 karakter/langkah
     res   : jawaban singkat di kotak hijau
     scores: (khusus TKP) skor tiap opsi 1-5, opsi jawaban harus skor 5
  yt_title (<=100 karakter), yt_desc (tanpa chapter; chapter ditempel otomatis dari `info`), cap (caption panjang sosmed), tags
"""
Y = {}

# Contoh: video pertama (tayang 2 Des 2026) - 10 soal HOTS TIU, 10:28. Jangan dipakai ulang, jadikan acuan format.
Y['contoh_tiu10'] = dict(
    label="TIU CPNS 2026", badge="HOTS", sub="SKD CPNS 2026 • TES INTELEGENSI UMUM", judul="10 SOAL HOTS TIU",
    yt_title="10 Soal HOTS TIU CPNS 2026 + Pembahasan Trik Cepat | Latihan SKD CPNS Terbaru",
    yt_desc="Latihan 10 soal HOTS TIU CPNS 2026 lengkap dengan pembahasan dan trik cepat. Tulis skormu di kolom komentar!\n\n"
            "Mau latihan lebih lengkap? Beli paket soal CPNS di fungsional.id: tryout CAT, ribuan soal SKD (TWK, TIU, TKP), pembahasan lengkap.",
    cap="", tags="#CPNS2026 #TIUCPNS #SoalTIU #SKDCPNS #LatihanSoalCPNS #fungsionalid",
    soals=[
 dict(cat="Deret Angka", q="Perhatikan deret berikut: 3, 5, 9, 17, 33, ... Bilangan berikutnya adalah ...",
      opts=["49", "57", "65", "63", "66"], ans=2, trik="Lihat selisih antarsuku",
      steps=[("Selisih: 5-3=2, 9-5=4, 17-9=8, 33-17=16", 'n'), ("Selisihnya selalu dikali 2", 'k'),
             ("Selisih berikutnya: 16 x 2 = 32", 'n'), ("33 + 32 = 65", 'n'),
             ("Cek pola lain: suku x 2 - 1 » 33 x 2 - 1 = 65", 'n')], res="65"),
 dict(cat="Deret Loncat", q="Perhatikan deret berikut: 4, 7, 8, 14, 16, 28, 32, ... Bilangan berikutnya adalah ...",
      opts=["48", "64", "60", "56", "52"], ans=3, trik="Pisahkan suku ganjil & genap",
      steps=[("Naik-turun tak beraturan » curigai deret loncat", 'k'), ("Suku ganjil: 4, 8, 16, 32 (x2)", 'n'),
             ("Suku genap: 7, 14, 28 (x2)", 'n'), ("Suku ke-8 = lanjutan suku genap", 'n'), ("28 x 2 = 56", 'n')], res="56"),
 dict(cat="Aritmetika Sosial", q="Harga sebuah barang dinaikkan 20%, lalu karena sepi pembeli harganya diturunkan 20%. "
      "Dibandingkan harga awal, harga akhir barang tersebut ...",
      opts=["Tetap sama", "Naik 4%", "Turun 2%", "Naik 2%", "Turun 4%"], ans=4, trik="Kalikan faktornya, jangan dijumlah",
      steps=[("Jebakan: +20% - 20% = 0 (tetap) (salah)", 'r'), ("Naik 20% » dikali 1,2", 'n'), ("Turun 20% » dikali 0,8", 'n'),
             ("1,2 x 0,8 = 0,96 » 96% harga awal", 'k'), ("Contoh: Rp100.000 » Rp120.000 » Rp96.000", 'n')], res="Turun 4%"),
 dict(cat="Kecepatan", q="Seorang pegawai berangkat ke kantor dengan kecepatan rata-rata 60 km/jam dan pulang lewat jalan yang sama "
      "dengan kecepatan 40 km/jam. Kecepatan rata-rata perjalanan pulang-pergi adalah ...",
      opts=["50 km/jam", "48 km/jam", "45 km/jam", "52 km/jam", "46 km/jam"], ans=1, trik="Rata-rata kecepatan bukan rata-rata biasa",
      steps=[("Jebakan: (60 + 40) : 2 = 50 (salah)", 'r'), ("Misal jarak 120 km (KPK 60 & 40)", 'n'),
             ("Pergi 120 : 60 = 2 jam, pulang 120 : 40 = 3 jam", 'n'), ("Total 240 km : 5 jam = 48 km/jam", 'k'),
             ("Rumus cepat: 2 x 60 x 40 : (60 + 40) = 48", 'n')], res="48 km/jam"),
 dict(cat="Perbandingan Kerja", q="Pak Andi dapat menyelesaikan sebuah laporan dalam 6 hari, sedangkan Bu Sinta dalam 3 hari. "
      "Jika mereka bekerja bersama, laporan selesai dalam ...",
      opts=["2 hari", "4,5 hari", "3 hari", "1,5 hari", "2,5 hari"], ans=0, trik="Ubah ke 'bagian kerja per hari'",
      steps=[("Pak Andi: 1/6 laporan per hari", 'n'), ("Bu Sinta: 1/3 = 2/6 laporan per hari", 'n'),
             ("Bersama: 1/6 + 2/6 = 3/6 = 1/2 per hari", 'k'), ("Waktu = 1 : 1/2 = 2 hari", 'n'),
             ("Rumus cepat: (6 x 3) : (6 + 3) = 2", 'n')], res="2 hari"),
 dict(cat="Silogisme", q="Semua pegawai yang disiplin mendapat tunjangan kinerja penuh. Sebagian pegawai tidak mendapat "
      "tunjangan kinerja penuh. Kesimpulan yang tepat adalah ...",
      opts=["Semua pegawai disiplin", "Semua pegawai tidak disiplin", "Sebagian pegawai tidak disiplin",
            "Sebagian pegawai disiplin tidak mendapat tunjangan", "Tidak dapat ditarik kesimpulan"], ans=2,
      trik="Kontraposisi: tidak Q » tidak P",
      steps=[("P1: Disiplin » dapat tunjangan penuh", 'n'), ("Kontraposisi: TIDAK dapat » TIDAK disiplin", 'k'),
             ("P2: Sebagian pegawai TIDAK dapat tunjangan penuh", 'n'), ("Maka sebagian pegawai itu pasti TIDAK disiplin", 'n'),
             ("Jebakan: 'semua' terlalu luas, data hanya 'sebagian'", 'r')], res="Sebagian pegawai tidak disiplin"),
 dict(cat="Penalaran Analitis", q="Lima orang (Rani, Sari, Tono, Umar, Vina) duduk berjajar menghadap ke depan. Rani di ujung kiri, "
      "Tono tepat di tengah, Sari tepat di sebelah kiri Vina, dan Umar tidak duduk di ujung. Siapa yang duduk di ujung kanan?",
      opts=["Sari", "Umar", "Tono", "Rani", "Vina"], ans=4, trik="Isi posisi yang PASTI dulu",
      steps=[("Pasti: Rani kursi 1, Tono kursi 3", 'n'), ("Sisa kursi: 2, 4, 5", 'n'),
             ("Sari tepat di kiri Vina » kursi 4 & 5", 'k'), ("Umar tidak di ujung » kursi 2 (benar)", 'n'),
             ("Urutan: Rani - Umar - Tono - Sari - Vina", 'n')], res="Vina"),
 dict(cat="Soal Cerita Umur", q="Umur ayah sekarang 3 kali umur anaknya. Sepuluh tahun lagi, umur ayah menjadi 2 kali umur "
      "anaknya. Umur anak sekarang adalah ...",
      opts=["8 tahun", "10 tahun", "12 tahun", "15 tahun", "20 tahun"], ans=1, trik="Tulis persamaan dari kondisi 'nanti'",
      steps=[("Misal umur anak = x, umur ayah = 3x", 'n'), ("10 tahun lagi: 3x + 10 = 2(x + 10)", 'k'),
             ("3x + 10 = 2x + 20", 'n'), ("x = 10", 'n'), ("Cek: 10 & 30 » nanti 20 & 40 (2 kali)", 'n')],
      res="10 tahun"),
 dict(cat="Analogi Verbal", q="DOKTER : STETOSKOP = ...",
      opts=["Guru : Murid", "Penulis : Buku", "Pilot : Bandara", "Petani : Cangkul", "Koki : Restoran"], ans=3,
      trik="Buat kalimat penghubung",
      steps=[("Kalimat: 'Dokter MEMAKAI stetoskop untuk bekerja'", 'k'), ("Guru : Murid » orang yang dilayani (salah)", 'r'),
             ("Penulis : Buku » hasil kerja (salah)", 'r'), ("Pilot : Bandara, Koki : Restoran » tempat kerja", 'r'),
             ("Petani MEMAKAI cangkul untuk bekerja (benar)", 'n')], res="Petani : Cangkul"),
 dict(cat="Peluang", q="Dua buah dadu dilempar bersamaan satu kali. Peluang muncul mata dadu berjumlah 7 adalah ...",
      opts=["1/12", "5/36", "1/9", "7/36", "1/6"], ans=4, trik="Hitung pasangan, bagi total kemungkinan",
      steps=[("Total kemungkinan: 6 x 6 = 36", 'n'), ("Jumlah 7: (1,6) (2,5) (3,4) (4,3) (5,2) (6,1)", 'n'),
             ("Ada 6 pasangan", 'k'), ("Peluang = 6/36 = 1/6", 'n'),
             ("Hafalkan: jumlah 7 punya pasangan terbanyak", 'n')], res="1/6"),
    ])
