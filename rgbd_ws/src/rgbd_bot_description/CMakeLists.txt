cmake_minimum_required(VERSION 3.8)
project(rgbd_bot_description)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY launch urdf worlds rviz src
  DESTINATION share/${PROJECT_NAME}
)

install(PROGRAMS
  # src/edge_detector.py
  # src/object_detector.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
