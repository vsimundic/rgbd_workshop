#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
IMAGE_NAME="ros2-humble-rgbd"
CONTAINER_NAME="ros2_humble_rgbd"

docker stop ${CONTAINER_NAME}
docker rm ${CONTAINER_NAME}

xhost +local:docker

docker run -it \
  --net=host \
  -e DISPLAY="${DISPLAY}" \
  -e QT_X11_NO_MITSHM=1 \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v "${ROOT_DIR}/rgbd_ws:/workspaces/rgbd_ws" \
  --name "${CONTAINER_NAME}" \
  "${IMAGE_NAME}"
