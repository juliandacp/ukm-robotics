# Autonomous Color Command Flight

Autonomous Color Command Flight adalah misi pesawat *fixed-wing* tanpa awak yang merespons perintah navigasi secara mandiri berdasarkan warna yang dilihat kamera. Program memakai **OpenCV** untuk mendeteksi warna dominan, lalu menerjemahkannya menjadi perintah terbang lewat **MAVLink** (`pymavlink`) pada simulator ArduPilot di Mission Planner. Seluruh warna dan perintah juga dihitung dan direkap di akhir misi.

### Navigasi Warna

| Warna | Aksi |
| --- | --- |
| Merah | Roll ke kanan (45°) sampai *heading* berubah sekitar 70° |
| Kuning | Roll ke kiri (45°) sampai *heading* berubah sekitar 70° |
| Hijau | *Default* (arah tidak berubah) |
| Biru | Kembali ke *home* (`RTL`) dan misi selesai |

Warna hanya diproses jika luas areanya lebih dari 7000 piksel. Selama manuver berlangsung, perintah warna Merah, Kuning, dan Hijau yang baru diabaikan, sedangkan Biru tetap diproses.

## Cara Menjalankan

Butuh Python 3, Mission Planner, webcam, dan library berikut:

```
pip install opencv-python numpy pymavlink
```

1. Buka Mission Planner, masuk ke menu **Simulation**, letakkan posisi awal di Pipalyatjara Airstrip, lalu pilih **Plane**.
2. Tunggu sampai simulator aktif dan terhubung.
3. Jalankan program dari folder tempat `fp.py` berada:

```
python color-command-flight.py
```

4. Setelah jendela kamera muncul, tunjukkan benda berwarna ke webcam.
5. Tekan **Q** pada jendela kamera untuk keluar, atau tunjukkan warna biru untuk `RTL`.

Program ini melakukan *force arm* yang melewati pemeriksaan keamanan, sehingga gunakan hanya di simulator.