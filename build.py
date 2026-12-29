"""Tiga halaman pakai kepala dan kaki yang sama, jadi dirakit di sini. Jalanin: python3 build.py"""
from pathlib import Path

UPDATED = "30 Desember 2026"
CONTACT = '<a href="https://www.instagram.com/rantawa.id/">DM Instagram @rantawa.id</a>'

HOME = """
<div class="container intro">
  <div>
    <h1>Jauh dari rumah, tetep ketawa.</h1>
    <p>Rantawa itu serial animasi pendek soal Jaya, anak rantau yang baru tiga bulan ngekos dan kerja di kota. Duitnya pas-pasan, kemejanya cuma satu, dan ada aja kejadiannya.</p>
    <ul class="watch">
      <li><a href="https://www.youtube.com/@rantawa">YouTube</a></li>
      <li><a href="https://www.tiktok.com/@rantawa.id">TikTok</a></li>
      <li><a href="https://www.instagram.com/rantawa.id/">Instagram</a></li>
    </ul>
  </div>
  <img src="jaya.jpg" width="640" height="640" alt="Jaya, cowok berambut keriting dengan hoodie hijau, tersenyum lebar">
</div>
<section class="about">
  <div class="container">
    <h2>Aplikasi Rantawa</h2>
    <p>Aplikasi Rantawa adalah alat kerja kami buat ngurus akun Rantawa sendiri. Alat ini mengirim episode baru ke YouTube, TikTok, dan Instagram, lalu membaca jumlah tayangan, suka, dan komentar supaya kami tahu cerita mana yang disukai penonton.</p>
    <p>Data apa yang dipakai dan disimpan dijelaskan di <a href="privasi/">Kebijakan Privasi</a>. Aturan pakainya ada di <a href="ketentuan/">Ketentuan Layanan</a>.</p>
  </div>
</section>
"""

PRIVACY = f"""
<article class="legal"><div class="container">
<h1>Kebijakan Privasi</h1>
<p>Terakhir diperbarui {UPDATED}.</p>
<p>Halaman ini menjelaskan data yang dipakai aplikasi Rantawa, alat yang kami pakai buat mengurus akun Rantawa di YouTube, TikTok, Instagram, dan Facebook. Aplikasi ini cuma terhubung ke akun yang pemiliknya sudah memberi izin lewat halaman login resmi tiap platform.</p>
<h2>Data yang dibaca</h2>
<p>Nama dan foto profil akun yang terhubung, jumlah pengikut, daftar video, dan angka performanya seperti tayangan, suka, komentar, serta lama tontonan. Aplikasi juga bisa mencari video publik di YouTube buat riset cerita.</p>
<h2>Data yang dikirim</h2>
<p>Video, gambar sampul, judul, dan keterangan episode yang kami buat sendiri. Aplikasi mengirimnya ke akun yang terhubung setelah pemilik akun menyetujui.</p>
<h2>Penyimpanan</h2>
<p>Token izin disimpan di komputer dan server yang kami kelola, dengan akses terbatas. Kata sandi akun tidak disimpan oleh aplikasi. Angka performa dipakai buat laporan internal.</p>
<h2>Pihak lain</h2>
<p>Kami tidak menjual data dan tidak memakainya buat iklan. Data diproses lewat layanan yang membantu alat ini berjalan, seperti penyimpanan berkas, server, aplikasi pesan, dan asisten AI yang merangkum angka performa.</p>
<h2>Layanan Google dan YouTube</h2>
<p>Aplikasi memakai YouTube API Services. Pemakaiannya juga tunduk pada <a href="https://www.youtube.com/t/terms">Ketentuan Layanan YouTube</a> dan <a href="https://policies.google.com/privacy">Kebijakan Privasi Google</a>. Penggunaan informasi dari Google API mengikuti <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, termasuk syarat Limited Use.</p>
<h2>Mencabut izin dan menghapus data</h2>
<p>Izin bisa dicabut kapan saja lewat <a href="https://myaccount.google.com/permissions">pengaturan keamanan Google</a>, atau lewat menu aplikasi terhubung di pengaturan TikTok, Instagram, dan Facebook. Untuk minta data yang tersimpan dihapus, hubungi kami lewat {CONTACT}.</p>
<h2>Pengunjung situs ini</h2>
<p>Situs ini tidak memasang cookie atau pelacak dari kami. Situs disimpan di GitHub Pages, dan GitHub bisa mencatat alamat IP pengunjung buat keamanan.</p>
<h2>Kontak</h2>
<p>Pertanyaan soal privasi bisa dikirim lewat {CONTACT}.</p>
</div></article>
"""

TERMS = f"""
<article class="legal"><div class="container">
<h1>Ketentuan Layanan</h1>
<p>Terakhir diperbarui {UPDATED}.</p>
<h2>Tentang aplikasi</h2>
<p>Aplikasi Rantawa membantu pemilik akun mengirim video dan membaca angka performa di YouTube, TikTok, Instagram, dan Facebook. Aplikasi ini dibuat dan dipakai oleh tim Rantawa.</p>
<h2>Pemakaian</h2>
<p>Akun hanya boleh dihubungkan oleh pemiliknya atau orang yang diberi wewenang. Pemakai bertanggung jawab atas konten yang dikirim dan wajib mengikuti aturan tiap platform, termasuk <a href="https://www.youtube.com/t/terms">Ketentuan Layanan YouTube</a>.</p>
<h2>Hak cipta</h2>
<p>Tokoh, cerita, dan video Rantawa milik Rantawa. Silakan bagikan tautannya. Untuk mengunggah ulang videonya, minta izin dulu ke kami.</p>
<h2>Ketersediaan</h2>
<p>Aplikasi disediakan apa adanya. Fiturnya bisa berubah atau berhenti, misalnya karena platform mengubah aturannya.</p>
<h2>Berhenti memakai</h2>
<p>Akses bisa dihentikan kapan saja dengan mencabut izin di pengaturan akun tiap platform. Cara dan data yang terkait dijelaskan di <a href="../privasi/">Kebijakan Privasi</a>.</p>
<h2>Kontak</h2>
<p>Hubungi kami lewat {CONTACT}.</p>
</div></article>
"""


def page(path, title, description, body):
    root = "../" if "/" in path else "./"
    Path(__file__).with_name("index.html").parent.joinpath(path).write_text(f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="{root}jaya.jpg">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header class="site-head"><div class="container"><a class="brand" href="{root}">Rantawa</a></div></header>
<main>{body}</main>
<footer class="site-foot"><div class="container"><span>Rantawa, 2026</span>
<nav aria-label="Informasi"><a href="{root}privasi/">Kebijakan Privasi</a><a href="{root}ketentuan/">Ketentuan Layanan</a></nav></div></footer>
</body>
</html>
""", encoding="utf-8")


page("index.html", "Rantawa", "Serial animasi pendek soal anak rantau. Jauh dari rumah, tetep ketawa.", HOME)
page("privasi/index.html", "Kebijakan Privasi | Rantawa", "Data yang dipakai aplikasi Rantawa dan cara menghapusnya.", PRIVACY)
page("ketentuan/index.html", "Ketentuan Layanan | Rantawa", "Aturan pakai aplikasi Rantawa.", TERMS)
