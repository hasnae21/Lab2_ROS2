🤖 ROS 2 Lab 2: Services Implementation

This repository contains the solutions for **ROS 2 Lab 2 – Services**, developed as part of the ROS 2 learning curriculum. It includes four exercises that demonstrate how to create, use, and manage **ROS 2 services** using **Python**, **turtlesim**, and **custom service definitions**.

All code is tested on **Ubuntu 22.04** with **ROS 2 Humble**.

---

## 📁 Package Overview

- **Package name**: `service_practice`
- **Language**: Python
- **Key components**:
  - Custom service definitions (`.srv`)
  - Service servers for calculator, turtle status, turtle management, and emergency stop
  - Compatible with `turtlesim` simulation

---

## 🧪 Implemented Exercises

### 🎯 Exercise 1: Custom Calculator Service
- Supports **addition, subtraction, multiplication, and division** of two floating-point numbers.
- Returns a **meaningful error message** for division by zero.
- **Service name**: `/calculate`
- **Service type**: `service_practice/srv/Calculator`

### 🎯 Exercise 2: Turtle Status Service
- Subscribes to `/turtle1/pose` to track the turtle’s real-time position.
- Provides current **x, y, and theta** upon request.
- **Service name**: `/get_turtle_pose`
- **Service type**: `service_practice/srv/GetTurtlePose`

### 🎯 Exercise 3: Multi-Turtle Manager
- **Spawn** new turtles at specified positions (with duplicate name prevention).
- **List** all active turtle names.
- **Delete** a turtle by name.
- **Service names**:  
  - `/spawn_turtle`  
  - `/kill_turtle`  
  - `/list_turtles`

### 🎯 Exercise 4: Emergency Stop System
- Immediately **stops turtle movement** when triggered.
- Publishes zero velocity to `/turtle1/cmd_vel`.
- Requires a **reset call** to restore control.
- Works alongside `turtle_teleop_key`.
- **Service names**:  
  - `/e_stop` (trigger emergency stop)  
  - `/e_reset` (resume normal operation)

---

## 🛠️ How to Use

### Prerequisites
- ROS 2 Humble installed
- `turtlesim`:  
  ```bash
  sudo apt install ros-humble-turtlesim
  ```

### Build Instructions
```bash
cd ~/your_ros2_ws
colcon build --packages-select service_practice
source install/setup.bash
```

### Run Examples

#### 🔢 Calculator Service
```bash
# Terminal 1
ros2 run service_practice calculator_server

# Terminal 2
ros2 service call /calculate service_practice/srv/Calculator \
  "{a: 12.0, b: 4.0, operation: 'divide'}"
```

#### 🐢 Turtle Pose Service
```bash
ros2 run turtlesim turtlesim_node
ros2 run service_practice turtle_status_server
ros2 service call /get_turtle_pose service_practice/srv/GetTurtlePose "{}"
```
