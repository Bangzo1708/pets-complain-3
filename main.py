"""Pets Complain: One Line, One Laugh -- ronde 3 (entry pengganti).

Tiga varian kandidat, dinilai dengan kriteria juri (urut prioritas):
  1. Satu baris keluhan kucing/anjing tentang manusianya, dalam suara hewan itu.
  2. Ketawa di bacaan pertama, ada lelucon sungguhan (bukan observasi hangat).
  3. Terdengar seperti hari spesifik satu hewan, dari keluhan kecil hidupnya.
  4. Satu baris ketat, tanpa setup, tanpa filler.
  5. Sudut segar -- bukan jalan-jalan, makan malam, atau vacuum.

Varian A (kucing, privasi kamar mandi):
  "He locks the bathroom door like I haven't seen him at his worst -- I lick
  my own butt, Greg. We're past secrets."
  Penilaian: kriteria 1 kuat (suara kucing blak-blakan, menyapa manusia
  dengan nama); kriteria 2 kuat (punchline "We're past secrets" jadi
  kalimat sendiri -- jeda titik bikin pukulannya mendarat setelah pengakuan
  kucing yang blak-blakan); kriteria 3 kuat (kucing memang mengintip ke
  kamar mandi -- ini harinya kucing, bukan manusia berbulu);
  kriteria 4 kuat (satu baris padat, tanpa filler); kriteria 5 kuat
  (sudut privasi kamar mandi, bukan klise jalan/makan/vacuum).

Varian B (anjing, cermin):
  "He says 'who's a good boy' to the mirror every morning, then wonders
  why I have separation anxiety."
  Penilaian: kriteria 1 kuat; kriteria 2 lumayan (ironinya lucu, tapi
  punchline-nya butuh sedetik mikir -- kalah cepat dari A); kriteria 3
  sedang (cermin pagi kurang "hari anjing" dibanding A); kriteria 5 kuat.
  Kalah dari A di kriteria 2 dan 3.

Varian C (anjing, menggonggong ke TV):
  "He apologizes to the delivery driver for my barking, then barks at the
  TV himself when his team loses."
  Penilaian: kriteria 1 kuat; kriteria 2 sedang (lebih observasi lucu
  daripada punchline tajam); kriteria 3 kuat (kurir + TV = hari anjing
  yang spesifik); kriteria 5 kuat. Kalah dari A di kriteria 2 -- tidak
  ada kalimat yang bikin ketawa seketika.

PILIHAN: Varian A. Paling nempel tema, paling orisinal, punchline paling
tajam di bacaan pertama ("we're past secrets" setelah pengakuan kucing
yang blak-blakan). Bukan premis ronde 2 (laptop), bukan klise jalan,
makan malam, atau vacuum.
"""

import os

# Baris terpilih (Varian A). Satu baris, tanpa newline di akhir.
ENTRY = (
    "He locks the bathroom door like I haven't seen him at his worst "
    "\u2014 I lick my own butt, Greg. We're past secrets."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validasi gate di dalam program: 1-140 karakter, bukan cuma whitespace,
    # satu baris, UTF-8.
    text = ENTRY
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"gate gagal: panjang {len(text)} karakter, harus 1-140")
    if not text.strip():
        raise SystemExit("gate gagal: hanya whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate gagal: bukan satu baris")
    text.encode("utf-8")  # pastikan bisa di-encode sebagai UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Verifikasi read-back byte-identik.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise SystemExit("verifikasi gagal: isi file tidak byte-identik")
    print(f"OK: {len(text)} karakter -> {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
