<div align="center">

# Autonomous Robot Navigation System

## KPP Pelatihan Dasar

</div>

Autonomous Robot Navigation System merupakan program yang dirancang untuk menentukan rute optimal bagi sebuah robot otonom dalam menavigasi jaringan jalan dari titik awal (**S**) menuju titik tujuan (**T**). Setiap jalan memiliki panjang dasar dan kemungkinan terdapat *obstacle* yang menambah konsumsi energi robot saat melintasinya. Program bertujuan menentukan jalur dengan **total konsumsi energi minimum** berdasarkan beberapa kondisi, yaitu:
- Pengaruh waktu perjalanan (jam ganjil dan genap).
- Kemampuan menunggu pada *rest point*.
- Pengisian ulang energi pada *charging station*.
- Keterbatasan kapasitas energi maksimum robot.

## Sample Case

### Sample Case 1

**Input:**

```text
6 7

S A 200 0
A B 300 50
A C 150 0
B D 400 100
C D 100 0
D E 250 0
E T 200 0

S T
C
E
M
-
1
```

**Output:**

```text
Total energi minimum: 960

Jalur:
S -> A -> C -> D -> E -> T

Waktu tiba:
S (menit 0)
A (menit 2)
C (menit 4)
D (menit 6)
E (menit 8)
T (menit 10)
```

### Sample Case 2

**Input:**

```text
4 3

S A 600 200
A B 300 0
B T 200 0

S T
-
-
-
-
1
```

**Output:**

```text
Robot gagal dalam mencapai tujuan :(
```