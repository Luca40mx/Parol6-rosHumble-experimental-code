"""Show the arm model in RViz, with sliders to move it.

    ros2 launch robot_bringup rviz_display.launch.py

No Arduino needed: the sliders publish the angles themselves, on
/rviz/joint_states. The real arm never uses that topic: the bridge publishes
the real angles on /robot/joint_states. So these made-up angles cannot reach
anything that drives a motor, and the simulation can be left running while the
real arm works.
This is for checking the URDF and the meshes, not for watching the real robot.

The three nodes it starts:
  robot_state_publisher       from the angles, works out where every part is -> /tf
  joint_state_publisher_gui   the little window with the six sliders
  rviz2                       draws /tf
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    # Three packages are involved, so three paths: the model lives in
    # robot_description, the RViz layout lives here in robot_bringup, and the
    # YAML parameters (which this launch file does not use) live in robot_config.
    description_pkg = get_package_share_directory('robot_description')
    bringup_pkg = get_package_share_directory('robot_bringup')

    urdf_file = os.path.join(description_pkg, 'urdf', 'parol6.urdf')
    rviz_file = os.path.join(bringup_pkg, 'rviz', 'parol6.rviz')

    with open(urdf_file, 'r') as f:
        robot_description = f.read()

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description}],
            remappings=[('/joint_states', '/rviz/joint_states'),],
            output='screen',
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            remappings=[('/joint_states', '/rviz/joint_states'),],
            output='screen',
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', rviz_file],
            output='screen',
        ),
    ])
