# Intelligent Warehouse Robot Simulator

An advanced **Python-based warehouse automation simulator** that models autonomous mobile robots (AMRs) operating inside a modern fulfillment center. The project demonstrates intelligent robot navigation, multi-robot coordination, task scheduling, collision avoidance, and real-time warehouse visualization using **Pygame**.

Inspired by industrial warehouse automation systems used by companies like Amazon, the simulator provides a modular framework for experimenting with robotics algorithms, fleet management strategies, and autonomous logistics.

---

## Overview

The Intelligent Warehouse Robot Simulator recreates the workflow of an automated warehouse where multiple robots receive pickup and delivery tasks, compute optimal routes, avoid collisions, and transport packages between storage locations and delivery points.

The project is designed with scalability in mind, allowing developers to gradually integrate more advanced robotics concepts such as dynamic path planning, battery management, charging stations, AI-based scheduling, ROS integration, and digital twins.

---

## Features

### Autonomous Robot Navigation

* Grid-based warehouse environment
* A* pathfinding algorithm
* Optimal route generation
* Smooth movement simulation

### Multi-Robot Coordination

* Fleet management system
* Intelligent task assignment
* Robot state management
* Parallel robot execution

### Collision Avoidance

* Reservation-based movement
* Conflict detection
* Waiting and rerouting strategies
* Safe navigation in shared spaces

### Warehouse Simulation

* Interactive warehouse visualization
* Storage racks and obstacles
* Pickup and delivery locations
* Real-time simulation updates

### Task Scheduling

* Task queue management
* Nearest available robot allocation
* Efficient workload distribution
* Dynamic task execution

### Dashboard & Analytics

* Active robot monitoring
* Task statistics
* Warehouse performance metrics
* Simulation status visualization

---

## Project Structure

```text
warehouse_robot_simulator/
│
├── warehouse.py          # Warehouse environment
├── robot.py              # Robot behavior and state machine
├── robot_manager.py      # Fleet management
├── scheduler.py          # Task allocation
├── collision_manager.py  # Collision detection & avoidance
├── renderer.py           # Pygame visualization
├── dashboard.py          # Statistics dashboard
├── task.py               # Task definitions
├── settings.py           # Configuration
├── utils.py              # Helper functions
├── assets/               # Images and resources
└── maps/                 # Warehouse layouts
```

---

## Robot Workflow

```text
Task Generated
      │
      ▼
Scheduler Assigns Robot
      │
      ▼
Robot Plans Path (A*)
      │
      ▼
Navigate to Pickup
      │
      ▼
Collect Package
      │
      ▼
Navigate to Destination
      │
      ▼
Deliver Package
      │
      ▼
Return to Idle State
```

---

## Robot State Machine

```text
Idle
 │
 ▼
Task Assigned
 │
 ▼
Moving to Pickup
 │
 ▼
Picking Package
 │
 ▼
Moving to Delivery
 │
 ▼
Delivering
 │
 ▼
Idle
```

---

## Technologies Used

* **Python 3.11**
* **Pygame**
* Object-Oriented Programming (OOP)
* A* Pathfinding Algorithm
* Priority Queue (heapq)
* Modular Software Architecture

---

## Future Enhancements

* Multi-floor warehouse support
* Dynamic obstacle avoidance
* Battery monitoring system
* Automatic charging stations
* Advanced task scheduling algorithms
* Cooperative multi-robot planning
* Inventory management system
* Warehouse heatmaps and analytics
* Reinforcement Learning-based navigation
* ROS 2 integration
* Gazebo simulation support
* Digital Twin implementation
* MQTT/Cloud monitoring
* REST API for external integrations

---

## Learning Objectives

This project serves as a practical implementation of concepts in:

* Autonomous Mobile Robotics (AMR)
* Warehouse Automation
* Artificial Intelligence
* Path Planning Algorithms
* Multi-Agent Systems
* Fleet Management
* Simulation and Visualization
* Robotics Software Engineering

---

## Getting Started

```bash
git clone https://github.com/your-username/intelligent-warehouse-robot-simulator.git

cd intelligent-warehouse-robot-simulator

pip install -r requirements.txt

python main.py
```

---

## Contribution

Contributions are welcome. Feel free to fork the repository, create a feature branch, and submit a pull request. Suggestions, bug reports, and improvements are always appreciated.

---

## License

This project is licensed under the MIT License.

---

## Author

Developed as a robotics and warehouse automation project to explore autonomous navigation, intelligent scheduling, and scalable fleet management for modern fulfillment centers.
