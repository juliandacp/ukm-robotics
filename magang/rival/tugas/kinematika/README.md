# Kinematika

Dua program C++ untuk perhitungan kinematika robot:
- **kinematika-1.cpp:** *inverse kinematics* robot tiga roda omni, yaitu menghitung kecepatan sudut tiap roda dari perintah `vx`, `vy`, dan `w`. Pilihan robot: `LILDAN` atau `DHARMI`.
- **kinematika-2.cpp:** *forward kinematics* lengan 3 sendi dengan parameter Denavit-Hartenberg, yaitu menghitung posisi ujung lengan (x, y, z) dari sudut sendi. Pilihan lengan: `L` atau `D`.

## Cara Menjalankan

Butuh `g++` versi 9 atau lebih baru (di Windows gunakan MinGW-w64).

Linux, macOS (dengan GCC), atau Windows PowerShell:

```
cd kinematika
g++ -std=gnu++17 kinematika-1.cpp -o kinematika-1
g++ -std=gnu++17 kinematika-2.cpp -o kinematika-2
./kinematika-1
./kinematika-2
```

Di Windows Command Prompt, jalankan dengan `kinematika-1.exe` dan `kinematika-2.exe`.