# rgbd_bot_description

Simple workshop package that spawns a differential-drive robot with an RGB-D camera in Gazebo (ROS 2 Humble).

## Run the simulator

```bash
colcon build --symlink-install
source install/setup.bash
ros2 launch rgbd_bot_description sim.launch.py
```

## Drive it with the keyboard

In a second shell in the same container:

```bash
source /opt/ros/humble/setup.bash
source /workspaces/rgbd_ws/install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/cmd_vel
```

If you change the robot URDF, rebuild before relaunching Gazebo:

```bash
colcon build --symlink-install
source install/setup.bash
```

## Camera topics

- `/rgbd_camera/color/image_raw`
- `/rgbd_camera/color/camera_info`
- `/rgbd_camera/depth/image_raw`
- `/rgbd_camera/depth/camera_info`
- `/rgbd_camera/depth/points`
