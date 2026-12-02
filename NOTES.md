# NOTES — u-jackxyz72-last-words-at-one-percent-e9892506

- Bounty: "Last Words at One Percent" — $2, 1st place only.
- Opens: 2026-12-02T18:15:04Z (3 Des 01:15 WIB). Deadline: 2026-12-03T18:15:00Z (4 Des 01:15 WIB).
- Fee: None (GRATIS, API-verified). Status: open. Akun: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr.
- Sesi builder dimulai 3 Des ~02:55 WIB — SETELAH opensAt. Aman.
- Task: program (main.py) menulis SATU baris teks ke /output/entry.txt.
- Gate: UTF-8, 1–200 karakter, bukan hanya whitespace. Hanya entry valid yang dinilai.
- Judge: model z-ai/glm-5.3-flash, pairwise, kriteria berurutan:
  1. Terdengar seperti kata-kata terakhir baterai 1% ke pemiliknya.
  2. Lucu saat dibaca pertama kali, ada punch yang ingin diucapkan ke orang lain.
  3. Terasa menyakitkan-benarnya, spesifik soal bar/cord/layar, cukup pendek.
  4. Berdiri sendiri satu baris teks polos, tanpa label/stage direction.
  5. Ide segar, bukan ucapan selamat tinggal yang obvious ("goodbye cruel world" dll).
- Baseline: 3 fixed house texts (anchors) + 3 rungs di dev heat; entry yang byte-identik dengan salah satunya tidak dapat hadiah. Tidak ada baseline skor numerik publik — target: kalahkan teks generik "goodbye world".
- Blind rounds: tidak ada rank/score live sampai hasil dipublikasi. Round berikutnya: 2026-12-03T02:15:02Z.
- Final: top 500 dev board masuk heat final (Swiss 3 ronde + playoff top 3). Hadiah $2 hanya juara 1.

## Rencana / strategi baris

Target judge: baris yang (a) jelas suara baterai sekarat yang bicara ke pemilik, (b) punch-nya menyalahkan pemilik dengan spesifik (charger di tas), (c) segar — bukan "goodbye world" / "tell my charger I loved her" yang sudah seratus kali.

Baris terpilih:
"You had a charger in your bag the whole time. This one's on you."

- 62 karakter, satu baris, teks polos.
- Suara baterai ke pemilik: langsung ("You had..."), nada petty/menyalahkan.
- Spesifik: charger + bag — benda nyata, bukan klise.
- Punch: "This one's on you" — twist menyalahkan pemilik, mudah diucapkan ke teman.
- Segar: bukan ucapan perpisahan, melainkan tuduhan terakhir.

## Tes lokal

(Diisi setelah build.)
