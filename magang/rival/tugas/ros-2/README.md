# Turtlesim Name Writer

Package ROS 2 bernama `Juli` yang menggerakkan turtle di Turtlesim untuk menulis nama **JULI**. Program mengatur gerak turtle lewat topic `/turtle1/cmd_vel`, membaca posisinya dari `/turtle1/pose`, serta memakai service `set_pen` dan `teleport_absolute`.

## Cara Menjalankan

Butuh Ubuntu 22.04 dengan ROS 2 Humble, `colcon`, dan `turtlesim`:

```
sudo apt install ros-humble-desktop ros-humble-turtlesim python3-colcon-common-extensions
```

Build dari folder `ros-2`:

```
cd ros-2
source /opt/ros/humble/setup.bash
colcon build
```

Terminal 1, jalankan Turtlesim:

```
source /opt/ros/humble/setup.bash
ros2 run turtlesim turtlesim_node
```

Terminal 2, dari folder `ros-2`, jalankan program:

```
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run Juli Juli-Writer
```
