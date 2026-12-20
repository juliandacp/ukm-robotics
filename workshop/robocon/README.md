# KPP ROBOCON: Game Eligibility Analyzer

Program Game Eligibility Analyzer merupakan program berbasis C++ yang dirancang untuk menganalisis kelayakan sebuah game berdasarkan genre dan karakteristik yang dimilikinya. Program ini menerapkan konsep **Object-Oriented Programming (OOP)** menggunakan *inheritance* dengan class `Game` sebagai parent class dan tiga genre game sebagai derived class, yaitu **RPG**, **FPS**, dan **Strategy**. Pengguna dapat memilih jenis game, memasukkan informasi umum serta karakteristik khusus dari genre tersebut, kemudian program akan menentukan apakah game tersebut **LAYAK DIMAINKAN** atau **TIDAK LAYAK DIMAINKAN** berdasarkan kriteria berikut:
- **RPG:** Rating minimal 7, alur cerita minimal 7.5, dan jumlah quest minimal 25.
- **FPS:** Rating minimal 7, jumlah map minimal 5, dan jumlah pemain aktif minimal 1.000.000.
- **Strategy:** Rating minimal 7 serta tingkat kompleksitas atau tingkat kesulitan minimal 5.

## Sample Case

### Sample Case 1

**Input:**

```text
1

The Witcher 3
CD Projekt Red
2015
9.5
250000

50
9
100
```

**Output:**

```text
=== JENIS GAME ===
1. RPG
2. FPS
3. Strategy
Pilih Game (1-3):
1

=== INFORMASI GAME ===
Nama Game: The Witcher 3
Developer: CD Projekt Red
Tahun Rilis: 2015
Rating (0-10): 9.5
Harga: Rp250000
Jumlah Karakter: 50
Alur Cerita (0-10): 9
Jumlah Quest: 100

=== ANALISIS GAME ===
Status: LAYAK DIMAINKAN
Alasan:
- Rating sangat baik (9.5/10)
- Alur cerita luar biasa (9/10)
- 100 quest tersedia
```

### Sample Case 2

**Input:**

```text
1

Game RPG Example
Unknown Developer
2024
6
150000

10
5
15
```

**Output:**

```text
=== JENIS GAME ===
1. RPG
2. FPS
3. Strategy
Pilih Game (1-3):
1

=== INFORMASI GAME ===
Nama Game: Game RPG Example
Developer: Unknown Developer
Tahun Rilis: 2024
Rating (0-10): 6
Harga: Rp150000
Jumlah Karakter: 10
Alur Cerita (0-10): 5
Jumlah Quest: 15

=== ANALISIS GAME ===
Status: TIDAK LAYAK DIMAINKAN
Alasan:
- Rating buruk (6/10)
- Alur cerita kurang (5/10)
- Quest yang tersedia hanya 15 quest
```

## Cara Menjalankan

Butuh compiler C++ yang mendukung C++17, misalnya `g++` versi 9 atau lebih baru. Di Windows, gunakan MinGW-w64.
<br>
Jalankan dari folder tempat `kpp.cpp` berada. Program membaca input dari keyboard (stdin), 

Windows (Command Prompt):

```
cd <folder>
g++ -std=c++17 kpp.cpp -o kpp
kpp.exe
```

Linux, MacOS, atau Windows (PowerShell):

```
cd <folder>
g++ -std=c++17 kpp.cpp -o kpp
./kpp
```