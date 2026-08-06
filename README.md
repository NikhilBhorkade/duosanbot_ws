# DuoSanBot — ROS 2 Autonomous Mobile Robot 🤖

![ROS2](https://img.shields.io/badge/ROS2-Humble-blue)
![Platform](https://img.shields.io/badge/Platform-Ubuntu%2022.04-orange)
![Nav2](https://img.shields.io/badge/Navigation-Nav2-green)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

DuoSanBot is a ROS 2-based Autonomous Mobile Robot (AMR) developed for autonomous navigation, mapping, localization, and hardware integration. Built on ROS 2 Humble, it demonstrates a complete mobile robot software stack — SLAM, Navigation2, robot modeling, and sensor integration — with an added dual-mode sanitization payload (disinfectant pump + UV-C module) for indoor sanitization applications.

DuoSanBot qualified for the **Aavishkar Zonal Level Project Competition (2025)**.

---

## Demo

<!-- Replace these paths with your actual filenames from the Photos/ and videos/ folders -->
| Robot Model (URDF) | Navigation in RViz2 | Gazebo Simulation |
|---|---|---|
| ![Robot Model](Photos/robot_model.jpg) | ![RViz Navigation](Photos/rviz_navigation.jpg) | ![Gazebo Sim](Photos/gazebo_sim.jpg) |

🎥 **Full demo video:** [Watch here](videos/demo.mp4)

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
- Dual-mode sanitization payload (disinfectant pump + UV-C module)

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
├── Photos/
├── videos/
├── build/      # generated, gitignored
├── install/    # generated, gitignored
└── log/        # generated, gitignored
```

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

The robot model includes:
- Differential Drive Base
- LiDAR
- Two Drive Wheels
- Two Caster Wheels
- Custom CAD Meshes
- URDF/Xacro Model

---

## Configuration Files

Configuration files for Navigation2, EKF, SLAM Toolbox, and Robot Parameters are located in:
```
src/duosanbot_core/params/
```

---

## Maps

Saved maps are available inside:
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

Skills: ROS 2 · Navigation2 · SLAM · Autonomous Mobile Robots · Python · C++ · Gazebo · RViz2 · Robot Localization

LinkedIn: https://linkedin.com/in/nikhilbhorkade

---

## License

This project is released for educational and research purposes.
