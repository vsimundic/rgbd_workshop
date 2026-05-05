# ROS 2 Humble RGB-D Workshop

This repository contains a ROS 2 Humble workshop setup built around a simulated differential-drive robot with an RGB-D camera in Gazebo.

The workspace includes:

- a Gazebo simulation with the robot and randomly placed colored objects
- Docker scripts for a preconfigured workshop environment
- a regular ROS 2 workspace that can also be built and run directly on the host machine

## Get the Repository

Clone the repository and enter the project directory:

```bash
git clone https://github.com/vsimundic/rgbd_workshop.git
cd rgbd_workshop
```

## Repository Structure

- `docker/`: Docker image, entrypoint, and helper scripts
- `rgbd_ws/`: ROS 2 workspace

## Simulation Environment

The simulation shows a mobile robot equipped with an RGB-D camera mounted at the front. The robot can be driven with keyboard teleoperation and publishes synchronized color, depth, and point cloud data.

The world also spawns several simple colored objects around the robot, which can be used in perception exercises such as image inspection, depth analysis, and object detection.

## Option 1: Run with Docker

### 1. Build the Docker image

From the repository root:

```bash
docker build -t ros2-humble-rgbd -f docker/Dockerfile docker
```

### 2. Start the container

On Linux with X11:

```bash
bash docker/run_container.sh
```

### 3. Build the workspace and launch the simulator

Inside the container:

```bash
cd /workspaces/rgbd_ws
rosdep update
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
ros2 launch rgbd_bot_description sim.launch.py
```

### 4. Drive the robot from a second shell

Open another shell in the running container:

```bash
bash docker/enter_container.sh
```

Then run:

```bash
source /opt/ros/humble/setup.bash
source /workspaces/rgbd_ws/install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/cmd_vel
```

Use the standard `teleop_twist_keyboard` keys to move the robot.

## Option 2: Run directly on the host machine

These steps assume ROS 2 Humble is already installed and available.

### 1. Install required apt packages

Install the host-side tools and ROS packages used by this workspace:

```bash
sudo apt update
sudo apt install -y \
	python3-colcon-common-extensions \
	python3-rosdep \
	ros-humble-gazebo-ros \
	ros-humble-cv-bridge \
	ros-humble-robot-state-publisher \
	ros-humble-teleop-twist-keyboard \
	ros-humble-xacro \
	ros-humble-rclpy \
	ros-humble-sensor-msgs
```

Initialize `rosdep` once if needed:

```bash
sudo rosdep init
```

### 2. Install workspace dependencies with rosdep

From the repository root:

```bash
source /opt/ros/humble/setup.bash
cd rgbd_ws
rosdep update
rosdep install --from-paths src --ignore-src -r -y
```

### 3. Build the workspace

```bash
source /opt/ros/humble/setup.bash
cd rgbd_ws
colcon build --symlink-install
source install/setup.bash
```

### 4. Launch the simulation

```bash
source /opt/ros/humble/setup.bash
cd rgbd_ws
source install/setup.bash
ros2 launch rgbd_bot_description sim.launch.py
```

### 5. Drive the robot from a second terminal

```bash
source /opt/ros/humble/setup.bash
cd rgbd_ws
source install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/cmd_vel
```

If you change the robot model, launch files, or Gazebo-related package files, rebuild before relaunching:

```bash
source /opt/ros/humble/setup.bash
cd rgbd_ws
colcon build --symlink-install
source install/setup.bash
```

## Useful Topics

After launching the simulation, the most relevant topics are:

- `/camera/color/image_raw`
- `/camera/color/camera_info`
- `/camera/depth/image_raw`
- `/camera/depth/camera_info`
- `/camera/depth/points`
- `/cmd_vel`
- `/odom`

Quick check:

```bash
ros2 topic list | grep -E "camera|points|cmd_vel|odom"
```

## Package

The main workshop package is `rgbd_bot_description`. It contains the robot description, launch files, Gazebo world, RViz configuration, and Python nodes used during the workshop.
