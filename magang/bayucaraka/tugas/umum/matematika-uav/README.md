# Matematika UAV

Program berbasis C++ untuk menghitung posisi relatif drone kedua terhadap drone pertama dalam sistem koordinat lokal (`base_link`) drone pertama. Perhitungan memakai pose kamera kedua drone (posisi dan orientasi *quaternion*), lalu diolah dengan **matriks transformasi homogen 4x4**.

Nilai yang digunakan:
- Posisi kamera terhadap `base_link`: 0,15 m pada sumbu z, tanpa rotasi.
- Transformasi dari drone pertama ke drone kedua: geser -1,3 m pada sumbu y dan *yaw* 10 derajat.

## Cara Menjalankan

Butuh `g++` versi 9 atau lebih baru (di Windows gunakan MinGW-w64).

Linux, macOS (dengan GCC), atau Windows PowerShell:

```
cd matematika-uav
g++ -std=gnu++17 matuav.cpp -o matuav
./matuav
```

Di Windows Command Prompt, jalankan dengan `matuav.exe`.