# Autonomous Adversary Chase Mission

Program berbasis Python dan MAVLink (`pymavlink`) untuk menerbangkan pesawat *fixed-wing* secara otonom di **Mission Planner**. Program membuat titik target secara acak dalam radius tertentu dari *home*, lalu pesawat terbang mengejar target tersebut. Setiap target yang tercapai menambah skor, kemudian target baru dibuat.

## Cara Menjalankan

Butuh Python 3, Mission Planner, dan library `pymavlink`:

```
pip install pymavlink
```

1. Buka Mission Planner, masuk ke menu **Simulation**, lalu pilih **Plane**. Letakkan posisi awal pesawat di sekitar koordinat *home*.
2. Tunggu sampai simulator aktif dan terhubung.
3. Jalankan program dari folder tempat file berada (ganti `mission.py` dengan nama file Anda):

```
python mission.py
```

Tekan **Ctrl+C** untuk menghentikan program. Pesawat di simulator tetap berada di mode terakhirnya.
<br>
Program ini melakukan *force arm* yang melewati pemeriksaan keamanan, sehingga gunakan hanya di simulator.