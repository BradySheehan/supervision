from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='supervision_ros2',
            executable='supervision_node',
            name='supervision_node',
            output='screen',
        ),
    ])
