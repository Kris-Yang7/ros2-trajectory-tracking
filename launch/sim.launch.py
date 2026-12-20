import os
from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

# 本文件在 <repo>/launch/sim.launch.py，parents[1] 就是仓库根
REPO_ROOT = Path(__file__).resolve().parents[1]


def generate_launch_description():
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py',
            )
        ),
        launch_arguments={'gz_args': 'empty.sdf'}.items(),
    )

    spawn = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-world', 'empty',
            '-name', 'diff_bot',
            '-file', str(REPO_ROOT / 'models' / 'diff_bot.urdf'),
            '-x', '0', '-y', '0', '-z', '0.2',
        ],
        output='screen',
    )

    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',   # /clock
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',   # /cmd_vel
            '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',   # /odom
        ],
        output='screen',
    )

    return LaunchDescription([gz_sim, spawn, bridge])