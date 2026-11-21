cmake_minimum_required(VERSION 3.8)
project(robot_bringup)

find_package(ament_cmake REQUIRED)

# No code to compile: this installs the launch files and the RViz layout.
# The YAML parameters live in robot_config, and the launch files read them
# from there.
install(DIRECTORY launch rviz
  DESTINATION share/${PROJECT_NAME})

ament_package()
