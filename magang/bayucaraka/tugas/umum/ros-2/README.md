# ROS 2

Kumpulan program ROS 2 berbasis C++ yang menerapkan komunikasi antar-*node* menggunakan **publisher**, **subscriber**, dan **service**.

### Task 1: Robot Analyzer

Memantau lokasi dan baterai robot, lalu memperkirakan sisa waktunya.

| Package | Executable | Fungsi |
| --- | --- | --- |
| `publisher` | `location` | Mengirim posisi ke `/gps` setiap detik, bertambah 1 |
| `publisher` | `battery` | Mengirim level baterai ke `/battery`, mulai 100% dan berkurang 2% per detik. Memberi peringatan di bawah 20% |
| `subscriber` | `robot` | Menghitung estimasi waktu: `baterai / (lokasi * 0.1)`. Jika kurang dari 10 detik, muncul peringatan perlu diisi daya |

### Task 2: Emergency Analyzer

Memantau suhu dan kecepatan robot, serta menyediakan *emergency stop*.

| Package | Executable | Fungsi |
| --- | --- | --- |
| `publisher` | `temperature` | Mengirim suhu acak 25–80 °C ke `/temperature`. Memberi peringatan di atas 70 °C |
| `publisher` | `speed` | Mengirim kecepatan acak 0,5–5 m/s ke `/speed` |
| `subscriber` | `emergency_analyzer` | Menampilkan status *idle* (suhu < 30 °C dan kecepatan < 1 m/s) atau kritis (suhu > 70 °C atau kecepatan > 4,5 m/s), serta memanggil service |
| `service` | `emergency_stop` | Menyediakan service `/emergency_stop` |

## Cara Menjalankan

Butuh Ubuntu 22.04 dengan ROS 2 Humble dan `colcon`:

```
sudo apt install ros-humble-desktop python3-colcon-common-extensions
```

Task 1 dan Task 2 memakai nama package yang sama, jadi gunakan terminal baru saat berpindah task. Setiap *node* dijalankan di terminal terpisah.

### Task 1

Build (dari folder `ros-2`):

```
cd task1
source /opt/ros/humble/setup.bash
colcon build
```

Di setiap terminal, masuk ke folder `task1`, lalu:

```
source /opt/ros/humble/setup.bash
source install/setup.bash
```

Kemudian jalankan satu perintah di masing-masing terminal:

```
ros2 run subscriber robot
ros2 run publisher location
ros2 run publisher battery
```

### Task 2

Build (dari folder `ros-2`):

```
cd task2
source /opt/ros/humble/setup.bash
colcon build
```

Di setiap terminal, masuk ke folder `task2`, lalu:

```
source /opt/ros/humble/setup.bash
source install/setup.bash
```

Kemudian jalankan satu perintah di masing-masing terminal:

```
ros2 run service emergency_stop
ros2 run subscriber emergency_analyzer
ros2 run publisher temperature
ros2 run publisher speed
```

Tekan **Ctrl+C** untuk menghentikan *node*.