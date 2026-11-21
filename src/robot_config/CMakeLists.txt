cmake_minimum_required(VERSION 3.8)
project(robot_config)

find_package(ament_cmake REQUIRED)

# This package holds no code: it installs config/ and nothing else, that is,
# the YAML files that are passed to the nodes as parameters. Every file you add
# to that folder is installed on its own.
# The nodes are started by robot_bringup, which reads the YAML files from here.
install(DIRECTORY config
  DESTINATION share/${PROJECT_NAME})

ament_package()
