#!/usr/bin/env python3
"""Launch file to visualize the arm robot in RViz2.

This launch file:
- reads the URDF from `urdf/arm.urdf`
- starts `robot_state_publisher` with the URDF as the `robot_description` parameter
- launches `rviz2` with a bundled RViz config that shows the RobotModel and TF

Usage:
  ros2 launch arm2d2 visualize_robot.launch.py
"""
import os

from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    pkg_share = get_package_share_directory('arm2d2')
    urdf_path = os.path.join(pkg_share, 'urdf', 'arm.urdf')
    rviz_config_file = os.path.join(pkg_share, 'launch', 'rviz', 'myconfig.rviz')

    # Read URDF
    if not os.path.exists(urdf_path):
        raise FileNotFoundError(f"URDF file not found: {urdf_path}")

    with open(urdf_path, 'r') as inf:
        robot_description = inf.read()

    # robot_state_publisher publishes TFs for the robot description
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description}],
    )

    # RViz2 node, loading our minimal RViz config
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config_file],
    )

    joint_state_publisher_gui = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui'
    )

    ld = LaunchDescription()
    ld.add_action(robot_state_publisher_node)
    ld.add_action(joint_state_publisher_gui)
    ld.add_action(rviz_node)
    return ld
