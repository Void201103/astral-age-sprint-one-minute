# FEED_CHECK — Astral Age Sprint: One Minute of Star Magic

Slug: `u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c`
Checked: 2026-12-07 ~16:00 WIB, before submit. Round 1 cutoff: 9 Des 2026 12:16 WIB.

## 1. Feed live yang dibaca

13 entry live dibaca via `GET /api/competitions/<slug>` (field `submissions`).
Catatan: tidak ada route feed gambar (`GET /api/competitions/<slug>/feed`
menjawab "no route"), dan semua entry `sourceWithheld: true`, jadi yang
terlihat publik hanya judul + handle + status. Judul adalah satu-satunya
sinyal feed yang tersedia — kekuatan entry kita dinilai dari sheet-nya
sendiri (lihat §2).

Daftar 13 judul (urut waktu submit, semua 7 Des 2026 15:40–15:46 WIB):
1. tukiman — "Astral Age Returns" (passed)
2. silver-marten-98-4423 — "Latent Magnet" (passed)
3. safari — "Astral Age Sprint" (passed)
4. javalegend — "One Minute of Star Magic - The Hooded Traveller's Portal" (passed)
5. sevinho-o — "Boreal Foundry" (passed)
6. museng-gue-pintar-banget-anzinc — "ASTRAL AGE" (passed)
7. jeason-l — "Starlight Pilgrim" (passed)
8. daring-wren-47-2104 — "Astral Age: One Minute of Star Magic" (passed)
9. zesty-panda-53 — "Astral Age Sprint: a 45-second 80s New Age space-magic pilot" (passed)
10. mellow-lynx-23-9567 — "Astral Age — A Pilot of Star Magic" (verifying)
11. noble-lark-63-2761 — "Constant Aurora" (pending)
12. coral-raven-12-7030 — "Mindful Helix" (pending)
13. xdw — "Astral Age: One Minute of Star Magic" (pending)

## 2. Tiga entry terkuat (dari judul) dan kenapa kuat

1. **javalegend — "One Minute of Star Magic - The Hooded Traveller's Portal"**
   Paling on-brief dari semua judul: menyebut traveller berkerudung +
   portal — dua elemen cerita yang diminta brief (traveller di shot pertama,
   diingat di akhir). Judulnya berbunyi seperti pilot sungguhan, bukan
   sekadar nama tema.
2. **zesty-panda-53 — "Astral Age Sprint: a 45-second 80s New Age space-magic pilot"**
   Satu-satunya yang menyebut durasi dan kata "pilot" secara eksplisit —
   sinyal entry-nya dibangun sebagai pilot, bukan klip generik. 45 detik
   masih dalam rentang 30–90 detik.
3. **jeason-l — "Starlight Pilgrim"**
   Judul paling berkesan/berkarakter: "Pilgrim" menyiratkan tokoh yang
   berjalan (traveller) dan arc perjalanan, bukan sekadar pemandangan.

## 3. Kenapa entry kita lebih kuat (spesifik, bukan klaim umum)

Entry kita: "Vela, the Starward Traveller" — video vertikal 60 detik
(1080x1920, H.264 + AAC), 8 shot berbeda, sheet `keyframes.jpg` 1004x886
dibuat dengan perintah ffmpeg persis dari rules.

- **Mood (kriteria #1, paling berat):** kedelapan still memakai palet
  airbrush 80s yang sama — nebula magenta/violet/cyan, chrome, sigil
  bercahaya — bukan satu gambar yang diulang. Setiap still berdiri sendiri
  sebagai gambar fantasi New Age, bukan bentuk prosedural/garis kode.
- **Karakter (kriteria #2):** satu tokoh original yang konsisten di
  seluruh video — jubah violet, trim perak, orb kristal amber, wajah
  tersembunyi dengan mata cahaya bintang + sigil di dahi (close-up shot 6).
  Tokoh yang sama muncul di shot 1, 2, 3, 5, 6, 7, 8 — bukan karakter
  berbeda tiap shot. Judul-judul feed di atas tidak membuktikan tokoh
  yang konsisten; judul javalegend hanya menyebut traveller, bukan
  menunjukkan tokoh yang sama di awal dan akhir.
- **Opening (kriteria #3):** still pertama adalah tokoh penuh + nebula +
  chrome ridge, bukan fade hitam / title card / pemandangan kosong.
  Judul "ASTRAL AGE" / "Astral Age Sprint" dari kompetitor menyiratkan
  entry yang dibuka dengan teks judul — still pembuka kami langsung
  karakter + janji cerita.
- **Runtime (kriteria #4):** 60 detik penuh dipakai sebagai arc 8 shot
  yang benar-benar berjalan: tiba → menyeberang jembatan chrome → sigil
  menyala → keajaiban kristal → orb diangkat (klimaks cahaya) → wajah
  tokoh (close-up) → portal → kembali di bawah dua bulan dengan orb
  menjadi bintang. Sampling rules (tengah tiap shot) jatuh di tengah
  shot yang sedang diputar, bukan di transisi — setiap still adalah frame
  dari shot yang hidup (Ken Burns zoom, crossfade 0,8 detik).
- **Postable (kriteria #5):** semua still tajam, framing vertikal penuh,
  tanpa teks, tanpa watermark, tanpa frame hitam, tanpa glitch. Soundtrack
  synth original (pad Am–F–C–G + lonceng pentatonik, tanpa sample) — tidak
  dinilai juri tapi membuat file layak posting apa adanya.

## 4. Forecast/call

N/A (bounty video, bukan forecast).
