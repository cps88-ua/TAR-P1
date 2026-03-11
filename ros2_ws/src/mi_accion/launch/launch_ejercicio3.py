from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration


def generate_launch_description():

    orden = LaunchConfiguration('orden')

    return LaunchDescription([

        DeclareLaunchArgument(
            'orden',
            default_value='7'
        ),

        Node(
            package='mi_accion',
            executable='server',
            name='fibonacci_action_server'
        ),

        Node(
            package='mi_accion',
            executable='client',
            name='fibonacci_action_client',
            parameters=[{'order': orden}]
        )

    ])
