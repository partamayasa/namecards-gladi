#!/usr/bin/env bash
# Validasi kartu nama di folder cards/.
# Dijalankan otomatis oleh GitHub Actions, dan bisa dicoba di laptop:  bash scripts/test-cards.sh
#
#   TC-01  Nama & jenis berkas: huruf kecil, angka, dan tanda hubung saja.
#          Kartu = cards/nama-anda.html. Boleh menambah berkas pendukung (gambar, CSS, JS, font),
#          langsung di cards/ atau di subfolder, misalnya cards/nama-anda/foto.jpg.
#   TC-02  Struktur HTML lengkap: <html>, <head>, <body>, </body>, </html>
#   TC-03  Berkas pendukung maksimal 1 MB per berkas.
#
# Prinsip fail-fast: berhenti di kesalahan pertama dengan exit code 1.
set -u

DIR="cards"
MAKS_BYTE=1048576
EKSTENSI="png|jpg|jpeg|gif|webp|svg|ico|css|js|woff|woff2"

gagal_nama() {
  echo "✗ [GAGAL] TC-01: Nama berkas '$1' tidak valid!"
  echo "  -> Hanya boleh huruf kecil, angka, dan tanda hubung (-)."
  echo "  -> Dilarang menggunakan huruf kapital dan spasi."
}

if [ ! -d "$DIR" ] || [ -z "$(ls -A "$DIR" 2>/dev/null)" ]; then
  echo "✗ [GAGAL] Folder $DIR/ kosong atau tidak ditemukan."
  echo "  -> Tambahkan kartu nama, misalnya $DIR/nama-anda.html."
  exit 1
fi

# Daftar semua isi cards/ (termasuk subfolder dan berkas tersembunyi), urut agar hasil selalu sama
mapfile -d '' SEMUA < <(find "$DIR" -mindepth 1 -print0 | sort -z)

# TC-01: nama & jenis berkas
jumlah_kartu=0
for f in "${SEMUA[@]}"; do
  name=$(basename "$f")
  rel=${f#"$DIR"/}
  if [ -d "$f" ]; then
    if ! [[ "$name" =~ ^[a-z0-9-]+$ ]]; then
      gagal_nama "$rel"
      echo "  -> Nama folder juga mengikuti aturan yang sama, misalnya $DIR/nama-anda/."
      exit 1
    fi
    continue
  fi
  lower=$(printf '%s' "$name" | tr 'A-Z' 'a-z')
  if [[ "$lower" == *.html ]]; then
    if ! [[ "$name" =~ ^[a-z0-9-]+\.html$ ]]; then
      gagal_nama "$rel"
      exit 1
    fi
    if [ "$rel" = "index.html" ]; then
      echo "✗ [GAGAL] TC-01: Nama berkas 'index.html' tidak boleh dipakai!"
      echo "  -> Nama ini disiapkan untuk halaman daftar kartu yang dibuat otomatis."
      echo "  -> Gunakan nama sendiri, misalnya $DIR/nama-anda.html."
      exit 1
    fi
    [[ "$rel" != */* ]] && jumlah_kartu=$((jumlah_kartu + 1))
  elif [[ "$lower" =~ \.($EKSTENSI)$ ]]; then
    if ! [[ "$name" =~ ^[a-z0-9][a-z0-9.-]*\.($EKSTENSI)$ ]]; then
      gagal_nama "$rel"
      exit 1
    fi
  else
    gagal_nama "$rel"
    echo "  -> Jenis berkas yang boleh: .html, gambar (.png .jpg .jpeg .gif .webp .svg .ico), .css, .js, font (.woff .woff2)."
    exit 1
  fi
done
if [ "$jumlah_kartu" -eq 0 ]; then
  echo "✗ [GAGAL] TC-01: Tidak ada kartu .html di folder $DIR/."
  echo "  -> Tambahkan kartu nama, misalnya $DIR/nama-anda.html."
  exit 1
fi
echo "[OK] TC-01: Format nama berkas valid"

# TC-02: struktur dokumen HTML (semua berkas .html)
for f in "${SEMUA[@]}"; do
  [[ -f "$f" && "$f" == *.html ]] || continue
  for tag in "<html" "<head" "<body" "</body>" "</html>"; do
    case "$tag" in
      "</"*) pattern="$tag" ;;          # tag penutup dicari persis
      *)     pattern="$tag[ >]" ;;      # tag pembuka boleh punya atribut
    esac
    if ! grep -Eqi -- "$pattern" "$f"; then
      shown="$tag"
      [[ "$tag" != *">" ]] && shown="$tag>"
      echo "✗ [GAGAL] TC-02: Struktur dokumen HTML '${f#"$DIR"/}' tidak lengkap!"
      echo "  -> Tag $shown tidak ditemukan."
      exit 1
    fi
  done
done
echo "[OK] TC-02: Struktur dokumen HTML lengkap"

# TC-03: ukuran berkas pendukung
jumlah_aset=0
for f in "${SEMUA[@]}"; do
  [[ -f "$f" && "$f" != *.html ]] || continue
  jumlah_aset=$((jumlah_aset + 1))
  ukuran=$(wc -c < "$f" | tr -d ' ')
  if [ "$ukuran" -gt "$MAKS_BYTE" ]; then
    kb=$(( (ukuran + 1023) / 1024 ))
    echo "✗ [GAGAL] TC-03: Berkas '${f#"$DIR"/}' terlalu besar (${kb} KB)!"
    echo "  -> Maksimal 1 MB (1024 KB) per berkas. Kecilkan atau kompres dulu gambarnya."
    exit 1
  fi
done
echo "[OK] TC-03: Berkas pendukung valid ($jumlah_aset berkas)"
