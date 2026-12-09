"""RViz view of one EN02-OP hand: side:=left|right, mount:=fixed|floating, joint sliders."""
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    xacro_file = os.path.join(get_package_share_directory('en02_op_description'), 'urdf',
                              'en02_op_standalone.urdf.xacro')
    description = ParameterValue(Command([
        'xacro ', xacro_file, ' side:=', LaunchConfiguration('side'),
        ' mount:=', LaunchConfiguration('mount')]), value_type=str)
    return LaunchDescription([
        DeclareLaunchArgument('side', default_value='right', choices=['left', 'right']),
        DeclareLaunchArgument('mount', default_value='fixed', choices=['fixed', 'floating']),
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': description}]),
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui'),
        Node(package='rviz2', executable='rviz2', arguments=['-f', 'world']),
    ])
