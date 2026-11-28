# 🪪 namecards

[![CI/CD Kartu Nama](https://github.com/partamayasa/namecards/actions/workflows/main.yml/badge.svg)](https://github.com/partamayasa/namecards/actions/workflows/main.yml)

**Repo latihan seri workshop CI/CD + Docker untuk pemula.**
Isinya kumpulan kartu nama sederhana berbentuk halaman HTML. Kamu cukup menambahkan kartu namamu sendiri —
lalu lihat bagaimana GitHub Actions memeriksanya secara otomatis, membungkusnya dengan Docker, sampai merilisnya ke server.

> Satu repo, satu jalur belajar: setiap materi menambah satu kemampuan baru pada repo yang sama.

### 📖 [Mulai belajar dari sini →](https://drive.google.com/drive/folders/1MFbJwew3t9yWuQ_gKs9K84fWpCrlQH9C?usp=sharing)

Panduan urutan belajar, link slide & handbook setiap materi, persiapan, dan cara bertanya saat menemui error.

---

## 🧭 Jalur belajar

| Materi | Judul | Setelah selesai, kartu namamu… |
|:---:|---|---|
| **01** | Mengapa Deployment Manual Tidak Lagi Cukup | dites otomatis setiap Pull Request, lalu tayang di hosting |
| **02** | Bungkus Sekali, Jalan di Mana Saja | berjalan di dalam container Docker, sama di laptop mana pun |
| **03** | Dari Commit ke Container | otomatis dibuat menjadi image dan dijalankan server setiap push |
| **04** | Uji Dulu, Baru Rilis | dicoba dulu di staging, lalu naik ke production dengan satu klik persetujuan |

Ikuti **berurutan** — materi berikutnya memakai hasil materi sebelumnya.
Slide dan handbook setiap materi ada di folder
[**00 - Mulai dari sini**](https://drive.google.com/drive/folders/1MFbJwew3t9yWuQ_gKs9K84fWpCrlQH9C?usp=sharing) —
buka dokumen *Mulai dari Sini* di dalamnya untuk link ke setiap materi.

---

## 🚀 Mulai dalam 5 menit (Materi 01)

1. **Fork** repo ini — tombol *Fork* di kanan atas.
2. Di repo fork-mu, buka tab **Actions** lalu klik tombol untuk mengaktifkan workflow (hanya sekali).
3. Buat berkas baru `cards/nama-kamu.html`. Paling mudah: salin [`cards/contoh-kartu.html`](cards/contoh-kartu.html) (sederhana) atau [`cards/gede-partamayasa.html`](cards/gede-partamayasa.html) (kreatif),
   lalu ganti nama dan isinya. Bisa langsung di web GitHub: **Add file → Create new file**.
4. Buka **Pull Request** ke repo ini (branch `main`) dan tunggu hasil tes di bagian bawah PR:
   🟡 sedang berjalan → ✅ lolos atau ❌ gagal.

<details>
<summary><b>Template kartu nama paling sederhana</b> (klik untuk membuka)</summary>

```html
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <title>Kartu Nama — Nama Kamu</title>
</head>
<body>
  <h1>Nama Kamu</h1>
  <p>Mahasiswa Informatika</p>
  <p>github.com/akun-kamu</p>
</body>
</html>
```
</details>

---

## ✅ Aturan kartu nama

Setiap Pull Request diperiksa oleh [`scripts/test-cards.sh`](scripts/test-cards.sh):

| Tes | Aturan | ✔️ Benar | ❌ Salah |
|---|---|---|---|
| **TC-01** | Nama berkas & folder hanya huruf kecil, angka, dan tanda hubung. Kartu berakhiran `.html`; berkas pendukung boleh berupa gambar, `.css`, `.js`, atau font | `budi-santoso.html`, `budi-santoso/foto.jpg` | `Budi Santoso.html`, `foto_profil.png`, `script.php` |
| **TC-02** | Dokumen HTML lengkap: ada `<html>`, `<head>`, `<body>`, `</body>`, `</html>` | semua tag ada | `</body>` terhapus |
| **TC-03** | Berkas pendukung maksimal **1 MB** per berkas | foto 300 KB | foto kamera 4 MB |

### Bebas berkreasi 🎨

Kartumu boleh seunik apa pun: warna, font, animasi CSS, foto, bahkan JavaScript. Supaya rapi, simpan berkas
pendukung di folder dengan namamu sendiri:

```text
cards/
├── budi-santoso.html          ← kartu (wajib, nama ditulis di <h1>)
├── budi-santoso.css           ← boleh: CSS terpisah
└── budi-santoso/              ← boleh: folder aset milikmu
    └── foto.jpg
```

Halaman daftar mengambil **nama dari `<h1>`** kartumu (kalau tidak ada, dari `<title>`), jadi pastikan namamu
tertulis di sana. Butuh inspirasi? Bandingkan [`contoh-kartu.html`](cards/contoh-kartu.html) (sederhana)
dengan [`gede-partamayasa.html`](cards/gede-partamayasa.html) (kreatif).

Contoh hasil tes di tab **Actions** (klik **Details** di PR):

```text
[OK] TC-01: Format nama berkas valid
[OK] TC-02: Struktur dokumen HTML lengkap
[OK] TC-03: Berkas pendukung valid (0 berkas)
```

```text
✗ [GAGAL] TC-01: Nama berkas 'Kartu Salah.html' tidak valid!
  -> Hanya boleh huruf kecil, angka, dan tanda hubung (-).
  -> Dilarang menggunakan huruf kapital dan spasi.
```

Mau cek sebelum push? Jalankan di laptop (Git Bash / terminal Linux / macOS):

```bash
bash scripts/test-cards.sh
```

---

## ⚙️ Apa yang terjadi setelah Pull Request?

```text
Pull Request ──► test-cards (cek kartu) ──► ✅ lolos ──► merge ke main ──► deploy-ssh (kirim ke hosting)
                                         └► ❌ gagal ──► perbaiki kartu, commit lagi
```

- **Tes selalu jalan** di setiap push dan Pull Request — kartu yang rusak tidak bisa lolos diam-diam.
- **Halaman daftar kartu dibuat otomatis** saat deploy (`scripts/build-index.py` → `cards/index.html`), jadi kartumu langsung muncul di daftar setelah di-merge. Karena itu, nama `index.html` tidak boleh dipakai untuk kartu.
- **Deploy hanya jalan setelah merge ke `main`** di repo ini. Di repo fork-mu, job deploy berstatus *skipped* — itu normal, bukan error.

---

## 📁 Struktur repo

```text
namecards/
├── .github/workflows/main.yml   ← pipeline GitHub Actions
├── cards/                       ← kartu nama peserta (*.html)
│   ├── contoh-kartu.html        ← contoh sederhana
│   └── gede-partamayasa.html    ← contoh kreatif
├── site/index.html              ← halaman depan situs (ikut di-deploy)
└── scripts/
    ├── test-cards.sh            ← skrip pemeriksa kartu
    └── build-index.py           ← pembuat halaman daftar kartu (dipakai saat deploy)
```

---

## 🔑 Kunci jawaban per materi

Tertinggal atau repo-mu rusak? Setiap branch berikut berisi kondisi repo **setelah materi tersebut selesai**,
persis seperti di handbook. Bandingkan dengan milikmu, atau salin berkas yang dibutuhkan.

| Branch | Isi tambahan |
|---|---|
| `main` | Titik awal Materi 01: kartu contoh, skrip tes, workflow tes + deploy |
| [`selesai-01`](../../tree/selesai-01) | Sama dengan `main` — kondisi setelah Materi 01 |
| [`selesai-02`](../../tree/selesai-02) | `latihan/02-docker/`: Dockerfile, halaman contoh, dan perintah Docker |
| [`selesai-03`](../../tree/selesai-03) | `Dockerfile`, `.dockerignore`, workflow build & push ke GHCR + deploy, `server/namecards/compose.yaml` |
| [`selesai-04`](../../tree/selesai-04) | Workflow staging & production, `server/namecards-staging/compose.yaml` |

Saat fork, GitHub hanya menyalin branch `main`. Untuk melihat kunci jawaban, klik nama branch di tabel,
atau ambil lewat terminal:

```bash
git remote add upstream https://github.com/partamayasa/namecards.git
git fetch upstream
git diff main upstream/selesai-03 -- .github/workflows/main.yml
```

---

## 🙋 Pertanyaan umum

**Workflow tidak jalan di repo fork-ku.**
Buka tab **Actions** di repo fork, lalu aktifkan workflow. GitHub menonaktifkannya secara default untuk repo hasil fork.

**Job `deploy-ssh` berstatus *skipped*.**
Normal. Deploy hanya berjalan di repo instruktur setelah merge ke `main`.

**`Permission denied` saat menjalankan skrip di laptop.**
Jalankan dengan `bash scripts/test-cards.sh`, atau beri izin dulu: `chmod +x scripts/test-cards.sh`.

**Workflow-ku ditolak karena error YAML.**
YAML sangat sensitif terhadap indentasi. Jangan memakai tombol **Tab** — gunakan 2 spasi.

**Boleh pakai gambar, CSS, atau JavaScript?**
Boleh! Simpan di `cards/` atau di folder `cards/nama-kamu/`, maksimal 1 MB per berkas. Berkas seperti `.php` tidak diizinkan demi keamanan server.

**Masih buntu?**
Buka job yang merah di tab **Actions**, baca baris error terakhirnya, lalu cari di tabel *Troubleshooting* pada handbook materi yang sedang kamu kerjakan. Kalau tetap buntu, tanyakan di grup kelas sambil mengirim screenshot log-nya.

---

<details>
<summary><b>📌 Catatan untuk instruktur</b></summary>

- Repo ini harus **publik**: fork lebih mudah, dan fitur persetujuan environment di Materi 04 gratis untuk repo publik.
- Secrets untuk job `deploy-ssh` Materi 01: `SSH_SERVER`, `SSH_USERNAME`, `SSH_PRIVATE_KEY`, `SSH_PORT`, dan `DEPLOY_PATH` (folder `public_html` di hosting; kartu dikirim ke `DEPLOY_PATH/cards`). Alamat, port, dan path sengaja disimpan di Secrets agar tidak terlihat di repo publik.
- Job `deploy-ssh` hanya berjalan bila **variabel** repo `DEPLOY_ENABLED` bernilai `true`
  (Settings → Secrets and variables → Actions → tab **Variables**). Selama hosting belum siap, biarkan kosong:
  job berstatus *skipped*, bukan gagal. Di repo fork peserta variabel ini tidak ada, jadi deploy juga dilewati.
- Simpan `scripts/test-cards.sh` dengan izin eksekusi (`git update-index --chmod=+x scripts/test-cards.sh`).
- Materi baru → tambahkan branch `selesai-NN` dari branch terakhir dan satu baris di tabel kunci jawaban.

</details>

---

Dibuat untuk seri workshop CI/CD + Docker oleh **Gede Partamayasa** — Senior System Administrator / Network Engineer, PT. Djingga Media Teknokreatif.
