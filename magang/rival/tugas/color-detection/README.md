# Color Detection

Program berbasis C++ dan OpenCV untuk mendeteksi warna **merah, kuning, hijau, dan biru** dari kamera secara *real-time*. Frame diubah ke ruang warna HSV, lalu setiap area warna dengan luas lebih dari 1000 piksel diberi kotak dan nama warnanya.

## Cara Menjalankan

Butuh Linux, `g++` dengan C++17, OpenCV 4, dan kamera. Di Ubuntu:

```
sudo apt install g++ pkg-config libopencv-dev
```

Alamat kamera di `color-detection.cpp` khusus untuk webcam Chicony tertentu. Lihat kamera yang tersedia dengan `ls /dev/v4l/by-id/`, lalu sesuaikan alamat pada `VideoCapture cam(...)`, atau ganti dengan `0` untuk kamera bawaan.

```
cd color-detection
g++ -std=c++17 color-detection.cpp -o color-detection $(pkg-config --cflags --libs opencv4)
./color-detection
```