# Mini Rover

Final project ini adalah pembuatan **Mini Rover**, yaitu robot beroda berukuran kecil yang dikendalikan lewat Bluetooth dan harus bisa memindai ArUco marker. Project ini terdiri dari program deteksi ArUco marker untuk bagian pemindaian dan aplikasi Android untuk mengendalikan rover.

## ArUco Marker Detection

Program berbasis C++ dan OpenCV untuk mendeteksi ArUco marker dari dictionary **DICT_5X5_1000** melalui kamera IP. Program menampilkan kotak, ID, dan titik pusat setiap marker, serta mencetak ID dan koordinat pusatnya di terminal.

### Cara Menjalankan

Butuh `g++` dengan C++17 dan OpenCV **4.6 atau lebih lama** beserta modul contrib (`aruco`). OpenCV 4.7 ke atas mengubah API ArUco sehingga kode ini tidak bisa di-compile. Di Ubuntu 24.04:

```
sudo apt install g++ pkg-config libopencv-dev libopencv-contrib-dev
```

Siapkan kamera IP (misalnya aplikasi IP Webcam di HP) pada jaringan yang sama dengan komputer, lalu sesuaikan alamat `http://10.124.28.141:8080/video` di `arucomarker-detection.cpp`.

```
cd final-project
g++ -std=c++17 arucomarker-detection.cpp -o arucomarker-detection $(pkg-config --cflags --libs opencv4)
./arucomarker-detection
```

## PSP Controller

Aplikasi Android buatan MIT App Inventor untuk mengendalikan Mini Rover lewat Bluetooth. Tersedia tombol arah dan stop, serta slider (0–99) untuk Gripper, Front/Back, Up/Down, dan Base.

- `controller/PSP2.apk`: file instalasi aplikasi.
- `controller/PSP2.aia`: source project App Inventor.

### Cara Menjalankan

1. Salin `controller/PSP2.apk` ke HP Android, lalu instal (izinkan instalasi dari sumber tidak dikenal).
2. Nyalakan Bluetooth dan *pairing* HP dengan modul Bluetooth rover.
3. Buka aplikasi, tekan **Show Device**, lalu pilih modul rover.
4. Gunakan tombol dan slider untuk mengendalikan Mini Rover.

Untuk mengubah aplikasi, buka [MIT App Inventor](https://ai2.appinventor.mit.edu), pilih **Projects > Import project (.aia)**, lalu unggah `controller/PSP2.aia`.