# Latihan Materi 02 — Bungkus Sekali, Jalan di Mana Saja

Folder ini berisi hasil praktik Materi 02. Jalankan dari dalam folder ini:

```bash
cd latihan/02-docker
docker build -t kartu-nama .
docker run -d --name web -p 8080:80 kartu-nama
```

Buka http://localhost:8080 — kartu nama tampil dari dalam container.

Perintah lain yang dipakai di Materi 02:

```bash
docker ps                 # melihat container yang berjalan
docker logs web           # melihat log container
docker stop web && docker rm web
docker compose up -d      # menjalankan lewat compose.yaml
docker compose down
```
