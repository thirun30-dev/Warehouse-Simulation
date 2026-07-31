# 🤖 Intelligent Warehouse Robot Simulator

> A modular, scalable, and intelligent warehouse automation simulator built with **Python** and **Pygame**, featuring autonomous mobile robots, A* path planning, multi-robot fleet management, task allocation, and collision avoidance.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.x-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Phase%202-blue)

---

# 📌 Project Overview

The **Intelligent Warehouse Robot Simulator** is a software simulation of an autonomous warehouse system inspired by modern fulfillment centers. It demonstrates how intelligent mobile robots navigate warehouse environments, collect packages, avoid obstacles, deliver items efficiently, and coordinate as a fleet.

The simulator is designed with a modular object-oriented architecture, allowing each subsystem—including robot management, task scheduling, path planning, rendering, and analytics—to evolve independently.

The project progresses from a **single autonomous robot (Level 1)** to a **multi-robot warehouse fleet (Phase 2)** with centralized task management and collision avoidance.

---

# 🎯 Objectives

* Simulate warehouse automation using autonomous robots.
* Implement optimal navigation using the A* search algorithm.
* Support multiple robots operating simultaneously.
* Demonstrate intelligent task allocation.
* Prevent robot collisions using reservation-based navigation.
* Visualize warehouse operations in real time.
* Provide a scalable architecture for future AI and robotics research.

---

# ✨ Features

## Level 1

* Autonomous warehouse robot
* Warehouse grid simulation
* Shelf obstacle generation
* A* path planning
* Automatic package pickup
* Delivery zone navigation
* Continuous mission execution
* Modular object-oriented architecture
* Real-time visualization with Pygame

## Phase 2

* Multi-robot fleet
* Robot Manager
* Task Manager
* Scheduler
* Collision Manager
* Fleet dashboard
* Warehouse analytics
* Performance statistics
* Task queue
* Multiple simultaneous delivery missions

---

# 🏗 System Architecture

```text
                           Warehouse Simulator

                                  │
         ┌────────────────────────┼────────────────────────┐
         │                        │                        │
         ▼                        ▼                        ▼
 Rendering Engine         Simulation Engine       Analytics Engine
         │                        │                        │
         │                        ▼                        │
         │                Warehouse Controller             │
         │                        │                        │
         ├──────────────┬─────────┼─────────┬──────────────┤
         ▼              ▼         ▼         ▼              ▼
 Warehouse        Robot Manager Task Manager Collision  Statistics
 Renderer                                       Manager
                             │
                 ┌───────────┼───────────┐
                 ▼           ▼           ▼
             Robot 1     Robot 2     Robot 3
```

---

# 📂 Project Structure

```text
warehouse_robot_simulator/

├── main.py
├── settings.py
├── warehouse.py
├── robot.py
├── robot_manager.py
├── package.py
├── task.py
├── task_manager.py
├── scheduler.py
├── collision_manager.py
├── pathfinding.py
├── renderer.py
├── analytics.py
├── dashboard.py
├── utils.py
│
├── assets/
│   ├── robots/
│   ├── packages/
│   ├── warehouse/
│   └── ui/
│
├── maps/
│
├── screenshots/
│
└── README.md
```

---

# 🤖 Robot State Machine

```text
                IDLE
                  │
                  ▼
        TASK ASSIGNED
                  │
                  ▼
      MOVING TO PACKAGE
                  │
                  ▼
          PICKING UP
                  │
                  ▼
    MOVING TO DELIVERY
                  │
                  ▼
         DELIVERING
                  │
                  ▼
          TASK COMPLETE
                  │
                  ▼
                IDLE
```

---

# 📦 Warehouse Workflow

```text
Package Generated
        │
        ▼
Task Created
        │
        ▼
Task Queue
        │
        ▼
Scheduler
        │
        ▼
Nearest Available Robot
        │
        ▼
A* Path Planning
        │
        ▼
Collision Manager
        │
        ▼
Robot Navigation
        │
        ▼
Package Pickup
        │
        ▼
Package Delivery
        │
        ▼
Mission Complete
```

---

# 🧠 Algorithms Used

### A* Search

Used to compute the shortest collision-free path between the robot's current position and its destination.

### Task Allocation

Current strategy:

* Nearest Idle Robot First

Future strategies:

* Hungarian Algorithm
* Genetic Algorithm
* Priority Scheduling
* Reinforcement Learning

### Collision Avoidance

* Cell reservation
* Waiting strategy
* Deadlock detection
* Path replanning

---

# 📊 Dashboard

The simulator dashboard displays:

* Fleet status
* Robot positions
* Current missions
* Active task queue
* Packages delivered
* Distance travelled
* Simulation timer
* Robot utilization
* Collision statistics
* FPS

---

# 🛠 Technology Stack

| Component            | Technology                  |
| -------------------- | --------------------------- |
| Programming Language | Python 3.11                 |
| Graphics             | Pygame                      |
| Path Planning        | A* Search                   |
| Architecture         | Object-Oriented Programming |
| Data Structures      | Priority Queue (heapq)      |
| Visualization        | Pygame Rendering            |

---

# 🚀 Future Enhancements

* Dynamic obstacle avoidance
* Battery management
* Charging stations
* Warehouse map editor
* Inventory management
* Fleet optimization
* ROS 2 integration
* Gazebo simulation
* SLAM-based navigation
* Digital Twin warehouse
* Reinforcement learning navigation
* Cloud-based monitoring dashboard
* REST API for warehouse control
* Multi-floor warehouse simulation

---

# 📸 Demo

## Screenshots

```text
screenshots/

warehouse.png

robot_navigation.png

package_pickup.png

delivery.png

dashboard.png
```

## Demo GIF

Add a short GIF showing:

* Robot planning a path
* Navigating the warehouse
* Picking up a package
* Delivering it successfully

---

# 📈 Development Roadmap

## ✅ Level 1

* Warehouse environment
* Autonomous robot
* A* path planning
* Package pickup
* Delivery system
* Mission loop

## 🚧 Phase 2

* Multi-robot fleet
* Robot Manager
* Task Manager
* Task allocation
* Collision avoidance
* Fleet dashboard
* Warehouse analytics

## 🔮 Phase 3 (Planned)

* Dynamic obstacles
* Battery-aware scheduling
* Autonomous charging
* AI-based task optimization
* ROS 2 integration
* Gazebo simulation
* Digital Twin implementation

---

# 🎓 Educational Outcomes

This project demonstrates practical applications of:

* Autonomous Mobile Robots (AMRs)
* Warehouse Automation
* Path Planning
* Multi-Agent Systems
* Robot Fleet Management
* Motion Planning
* Artificial Intelligence
* Industrial Automation
* Object-Oriented Software Engineering

---

# 📄 License

This project is released under the **MIT License**.

---

# 👨‍💻 Author

Developed as a robotics and automation project to explore intelligent warehouse systems, autonomous navigation, and scalable multi-robot coordination using Python.
