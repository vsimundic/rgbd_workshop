#!/usr/bin/env bash
set -e

source /opt/ros/${ROS_DISTRO}/setup.bash

if [ -f /workspaces/rgbd_ws/install/setup.bash ]; then
  source /workspaces/rgbd_ws/install/setup.bash
fi

exec "$@"
