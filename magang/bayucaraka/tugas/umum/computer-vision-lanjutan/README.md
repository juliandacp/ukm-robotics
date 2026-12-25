# Computer Vision Lanjutan

Program berbasis Python untuk mendeteksi piring pada video menggunakan model **YOLO** (format ONNX) dan memperkirakan posisinya dalam koordinat dunia nyata (X, Y, Z). Project ini terdiri dari dua tahap:

1. **Kalibrasi kamera** (`focal_length.py`): menghitung *focal length* kamera (fx, fy) dari foto papan catur dengan pola 9x6 titik sudut dan ukuran kotak 2,7 cm.
2. **Deteksi piring** (`inf_plate.ipynb`): mendeteksi piring pada setiap frame dengan *confidence* minimal 0,5, lalu menghitung posisi titik tengahnya.

Posisi dihitung dengan model kamera *pinhole*, dengan asumsi kamera tegak lurus terhadap bidang piring pada jarak 1,5 m:

```
X = (u - cx) * Z / fx
Y = (v - cy) * Z / fy
Z = 1,5 m
```

`(u, v)` adalah titik tengah *bounding box*, sedangkan `(cx, cy)` adalah titik tengah frame.

## Cara Menjalankan

Butuh Python 3 (dikembangkan dengan Python 3.10). Instal library:

```
pip install opencv-python numpy ultralytics onnxruntime notebook
```

Kedua program memakai path relatif, jadi jalankan dari folder `src`:

```
cd computer-vision-lanjutan/src
```

### 1. Kalibrasi Kamera

```
python focal_length.py
```

Program membaca `../img/chessboard_1.jpg` dan menampilkan nilai fx serta fy di terminal. Untuk memakai foto lain, ubah `IMAGE_PATH`.

### 2. Deteksi Piring

```
jupyter notebook inf_plate.ipynb
```

Jalankan semua cell secara berurutan (**Run All**). Semua video `.mp4` di folder `video` akan diproses, dan hasilnya disimpan ke `output` dengan nama `result_<nama_video>.mp4`. Tekan **q** untuk menghentikan video yang sedang diproses dan lanjut ke video berikutnya.

Nilai `FOCAL_LENGTH_X = 804.28`, `FOCAL_LENGTH_Y = 798.36`, dan `CAMERA_HEIGHT = 1.5` ditulis langsung di notebook. Sesuaikan nilainya jika kamera atau jaraknya berbeda.