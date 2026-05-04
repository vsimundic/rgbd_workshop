# ROS 2 Humble RGB-D Workshop (Docker)

This repository provides a ready-to-use Docker environment for a workshop where students use ROS 2 Humble and Gazebo with a simulated robot that has an RGB-D camera.

## Structure

- `docker/`: Docker image and entrypoint.
- `rgbd_ws/`: ROS 2 workspace.

## 1. Build the Docker image

From the repository root:

```bash
docker build -t ros2-humble-rgbd -f docker/Dockerfile docker
```

## 2. Run the container (with GUI support)

On Linux with X11:

```bash
xhost +local:docker

docker run -it --rm \
  --net=host \
  -e DISPLAY=$DISPLAY \
  -e QT_X11_NO_MITSHM=1 \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v $(pwd)/rgbd_ws:/workspaces/rgbd_ws \
  --name ros2_humble_rgbd \
  ros2-humble-rgbd
```

Or use the helper script:

```bash
bash docker/run_container.sh
```

## 3. Build and launch simulation inside container

```bash
cd /workspaces/rgbd_ws
rosdep update
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
ros2 launch rgbd_bot_description sim.launch.py
```

## 4. Drive the robot from the keyboard

Open a second shell in the same container:

```bash
docker exec -it ros2_humble_rgbd bash
```

Or use:

```bash
bash docker/enter_container.sh
```

Then run:

```bash
source /opt/ros/humble/setup.bash
source /workspaces/rgbd_ws/install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/cmd_vel
```

Use the standard `teleop_twist_keyboard` keys (`i`, `j`, `l`, `,`, `u`, `o`, `m`, `.`) to drive the robot.

## 5. Check camera topics

In another shell in the same container:

```bash
source /opt/ros/humble/setup.bash
source /workspaces/rgbd_ws/install/setup.bash
ros2 topic list | grep -E "image|points|camera_info"
```

Expected topics include:

- `/rgbd_camera/color/image_raw`
- `/rgbd_camera/depth/image_raw`
- `/rgbd_camera/depth/points`

## Notes for the workshop

- Students can use their VM while you run this setup on your host PC.
- If your host uses Wayland, use XWayland compatibility or adapt the container GUI forwarding.
