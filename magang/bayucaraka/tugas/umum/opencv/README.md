## Deskripsi

Dua program Python berbasis OpenCV untuk pengolahan gambar:
- **soal1.py:** mendeteksi paprika merah, oranye, kuning, dan hijau berdasarkan warna HSV, lalu memberi *bounding box* dan nama warna pada masing-masing paprika.
- **soal2.py:** menghitung total sisi huruf O dan H menggunakan deteksi kontur. Hasilnya **20 sisi**.

## Cara Menjalankan

Butuh Python 3. Instal library:

```
pip install opencv-python numpy
```

Jalankan dari folder `opencv` (di Linux atau macOS, gunakan `python3` jika perlu):

```
cd opencv
python tugas/soal1.py
python tugas/soal2.py
```

Hasil gambar ditampilkan di jendela baru dan disimpan ke `assets/output`. Tekan tombol apa saja untuk menutup jendela.