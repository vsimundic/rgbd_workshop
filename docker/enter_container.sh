#!/usr/bin/env bash
set -euo pipefail

CONTAINER_NAME="ros2_humble_rgbd"

docker exec -it "${CONTAINER_NAME}" bash