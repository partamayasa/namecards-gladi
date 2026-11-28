#!/usr/bin/env python3
"""Buat cards/index.html: halaman daftar semua kartu nama.

Dijalankan otomatis oleh GitHub Actions sebelum deploy (tidak perlu di-commit).
Coba di laptop:  python scripts/build-index.py   lalu buka cards/index.html di browser.

Kartu = berkas .html langsung di cards/ (bukan di subfolder). Nama diambil dari <h1>,
lalu dari <title>, lalu dari nama berkas — jadi kartu sekreatif apa pun tetap tercantum rapi.
"""
import datetime
import html
import pathlib
import re

CARDS = pathlib.Path("cards")
REPO = "https://github.com/partamayasa/namecards"


def bersihkan(potongan):
    teks = re.sub(r"<(script|style)\b.*?</\1>", " ", potongan, flags=re.I | re.S)
    teks = re.sub(r"<[^>]+>", " ", teks)
    return html.unescape(" ".join(teks.split()))


def ambil(pola, teks):
    m = re.search(pola, teks, re.I | re.S)
    return bersihkan(m.group(1)) if m else ""


def nama_kartu(path):
    """Nama dari <h1>; kalau tidak ada, dari <title> (tanpa awalan 'Kartu Nama —'); lalu nama berkas."""
    teks = path.read_text(encoding="utf-8", errors="replace")
    nama = ambil(r"<h1\b[^>]*>(.*?)</h1>", teks)
    if not nama:
        nama = re.sub(r"^\s*kartu\s+nama\s*[—–:\-|]\s*", "",
                      ambil(r"<title\b[^>]*>(.*?)</title>", teks), flags=re.I)
    if not nama:
        nama = path.stem.replace("-", " ").title()
    return nama[:80]


def inisial(nama):
    huruf = re.search(r"\w", nama)          # lewati emoji / simbol di depan nama
    return huruf.group(0).upper() if huruf else "★"


def main():
    kartu = sorted(
        ((nama_kartu(p), p.name) for p in CARDS.glob("*.html") if p.name != "index.html"),
        key=lambda x: x[0].lower(),
    )
    wib = datetime.timezone(datetime.timedelta(hours=7))
    waktu = datetime.datetime.now(wib).strftime("%d-%m-%Y %H:%M WIB")
    item = "\n".join(
        f'      <a class="kartu" href="{html.escape(berkas)}" title="{html.escape(nama)}">'
        f'<span class="inisial">{html.escape(inisial(nama))}</span>'
        f'<span class="nama">{html.escape(nama)}</span>'
        f'<span class="berkas">{html.escape(berkas)}</span></a>'
        for nama, berkas in kartu
    )
    halaman = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Daftar Kartu Nama Peserta</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{ font-family: system-ui, sans-serif; background: #f3f4f6; margin: 0; color: #111827; }}
    header {{ background: #fff; border-top: 6px solid #dc2626; padding: 32px 24px 24px; text-align: center;
              box-shadow: 0 2px 8px rgba(0,0,0,.05); }}
    h1 {{ margin: 0 0 6px; }}
    header p {{ margin: 4px 0; color: #4b5563; }}
    .jumlah {{ color: #dc2626; font-weight: 700; }}
    main {{ max-width: 1040px; margin: 0 auto; padding: 28px 20px 48px; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 16px; }}
    .kartu {{ display: flex; flex-direction: column; gap: 6px; background: #fff; border-radius: 12px; padding: 20px;
              text-decoration: none; color: inherit; box-shadow: 0 4px 14px rgba(0,0,0,.06);
              border-top: 4px solid #dc2626; transition: transform .15s, box-shadow .15s; }}
    .kartu:hover {{ transform: translateY(-3px); box-shadow: 0 10px 24px rgba(0,0,0,.10); }}
    .inisial {{ width: 44px; height: 44px; border-radius: 50%; background: #111827; color: #fff; display: grid;
                place-items: center; font-weight: 700; font-size: 1.2rem; }}
    /* semua kartu sama tinggi: area nama selalu 3 baris; nama lebih panjang dipotong "…" */
    .nama {{ font-weight: 700; font-size: 1.05rem; line-height: 1.3; min-height: calc(1.3em * 3);
             display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 3; line-clamp: 3;
             overflow: hidden; overflow-wrap: anywhere; }}
    .berkas {{ color: #6b7280; font-size: .85rem; font-family: ui-monospace, monospace;
               white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
    .kosong {{ text-align: center; color: #6b7280; }}
    footer {{ text-align: center; color: #6b7280; font-size: .85rem; padding-bottom: 32px; }}
    a.tautan {{ color: #dc2626; font-weight: 600; }}
  </style>
</head>
<body>
  <header>
    <h1>Kartu Nama Peserta</h1>
    <p><span class="jumlah">{len(kartu)} kartu</span> dari seri workshop CI/CD + Docker</p>
    <p>Mau kartumu muncul di sini? <a class="tautan" href="{REPO}">Fork repo namecards &amp; buka Pull Request</a></p>
  </header>
  <main>
    <div class="grid">
{item if kartu else '      <p class="kosong">Belum ada kartu.</p>'}
    </div>
  </main>
  <footer>Halaman ini dibuat otomatis oleh GitHub Actions · diperbarui {waktu}</footer>
</body>
</html>
"""
    (CARDS / "index.html").write_text(halaman, encoding="utf-8")
    print(f"cards/index.html dibuat: {len(kartu)} kartu")


if __name__ == "__main__":
    main()
