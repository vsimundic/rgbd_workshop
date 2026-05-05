import os
import sys

from ament_index_python.packages import get_package_share_directory

# Add the installed src/ directory to the path so spawn_objects is importable
sys.path.insert(0, os.path.join(get_package_share_directory("rgbd_bot_description"), "src"))

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare

from spawn_objects import make_spawn_nodes


def generate_launch_description() -> LaunchDescription:
    pkg_share = FindPackageShare("rgbd_bot_description")
    gazebo_ros = FindPackageShare("gazebo_ros")

    world_file = PathJoinSubstitution([pkg_share, "worlds", "workshop.world"])
    xacro_file = PathJoinSubstitution([pkg_share, "urdf", "rgbd_bot.urdf.xacro"])

    robot_description = ParameterValue(Command(["xacro ", xacro_file]), value_type=str)

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([gazebo_ros, "launch", "gazebo.launch.py"])
        ),
        launch_arguments={"world": world_file}.items(),
    )

    state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[{"use_sim_time": True, "robot_description": robot_description}],
    )

    spawn_robot = Node(
        package="gazebo_ros",
        executable="spawn_entity.py",
        output="screen",
        arguments=[
            "-entity",
            "rgbd_bot",
            "-topic",
            "robot_description",
            "-x",
            "0.0",
            "-y",
            "0.0",
            "-z",
            "0.15",
        ],
    )

    spawn_objects = make_spawn_nodes(count=10)

    return LaunchDescription([gazebo, state_publisher, spawn_robot, *spawn_objects])
