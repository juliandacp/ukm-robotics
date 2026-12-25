# Game Eligibility Analyzer

Program Game Eligibility Analyzer merupakan program berbasis C++ yang dirancang untuk menganalisis kelayakan sebuah game berdasarkan genre dan karakteristik yang dimilikinya. Program ini menerapkan konsep **Object-Oriented Programming (OOP)** menggunakan *inheritance* dengan class `Game` sebagai parent class dan tiga genre game sebagai derived class, yaitu **RPG**, **FPS**, dan **Strategy**. Pengguna dapat memilih jenis game, memasukkan informasi umum serta karakteristik khusus dari genre tersebut, kemudian program akan menentukan apakah game tersebut **LAYAK DIMAINKAN** atau **TIDAK LAYAK DIMAINKAN** berdasarkan kriteria berikut:
- **RPG:** Rating minimal 7, alur cerita minimal 7.5, dan jumlah quest minimal 25.
- **FPS:** Rating minimal 7, jumlah map minimal 5, dan jumlah pemain aktif minimal 1.000.000.
- **Strategy:** Rating minimal 7 serta tingkat kompleksitas atau tingkat kesulitan minimal 5.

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