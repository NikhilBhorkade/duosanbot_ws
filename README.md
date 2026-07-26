# DuoSanBot - ROS 2 Autonomous Mobile Robot

DuoSanBot is a ROS 2-based Autonomous Mobile Robot (AMR) developed for autonomous navigation, mapping, localization, and hardware integration. The project is built using ROS 2 Humble and demonstrates a complete mobile robot software stack, including SLAM, Navigation2, robot modeling, and sensor integration.

---

## Features

- ROS 2 Humble
- Autonomous Navigation using Nav2
- 2D SLAM
- Localization using EKF
- URDF/Xacro Robot Model
- RViz Visualization
- Hardware Bringup
- Launch files for different robot operations
- Custom Python nodes
- Robot meshes and CAD models
- Occupancy Grid Mapping

---

## Workspace Structure

```
duosanbot_ws/
│
├── src/
│   └── duosanbot_core/
│       ├── launch/
│       ├── maps/
│       ├── meshes/
│       ├── model/
│       ├── params/
│       ├── scripts/
│       ├── urdf/
│       ├── include/
│       ├── rviz/
│       ├── package.xml
│       └── CMakeLists.txt
│
├── build/
├── install/
└── log/
```

> **Note:** `build`, `install`, and `log` are generated automatically and should not be committed to Git.

---

## Software Requirements

- Ubuntu 22.04 LTS
- ROS 2 Humble
- Python 3
- colcon
- RViz2
- robot_state_publisher
- joint_state_publisher
- Navigation2
- SLAM Toolbox
- robot_localization

---

## Build the Workspace

```bash
cd ~/duosanbot_ws

source /opt/ros/humble/setup.bash

colcon build

source install/setup.bash
```

---

## Launch Files

### Hardware Bringup

```bash
ros2 launch duosanbot_core hardware.launch.py
```

### Mapping

```bash
ros2 launch duosanbot_core mapping.launch.py
```

### Localization

```bash
ros2 launch duosanbot_core localization.launch.py
```

### Navigation

```bash
ros2 launch duosanbot_core navigation.launch.py
```

### Complete Robot Bringup

```bash
ros2 launch duosanbot_core master_bringup.launch.py
```

---

## Robot Description

The robot model includes

- Differential Drive Base
- LiDAR
- Two Drive Wheels
- Two Caster Wheels
- Custom CAD Meshes
- URDF/Xacro Model

---

## Configuration Files

The project contains configuration files for

- Navigation2
- EKF
- SLAM Toolbox
- Robot Parameters

located in

```
src/duosanbot_core/params/
```

---

## Maps

Saved maps are available inside

```
src/duosanbot_core/maps/
```

---

## Project Highlights

- Autonomous Mobile Robot using ROS 2
- Modular Launch System
- Robot Localization
- 2D Mapping
- Autonomous Navigation
- Hardware Ready
- Easily Extendable

---

## Author

**Nikhil Bhorkade**

Robotics & Automation Engineer

Skills:
- ROS 2
- Navigation2
- SLAM
- Autonomous Mobile Robots
- Python
- C++
- Gazebo
- RViz2
- Robot Localization

LinkedIn: https://linkedin.com/in/nikhilbhorkade

---

## License

This project is released for educational and research purposes.
