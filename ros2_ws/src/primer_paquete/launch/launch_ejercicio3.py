from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    orden = LaunchConfiguration('orden')

    return LaunchDescription([

        DeclareLaunchArgument(
            'orden',
            default_value='7'
        ),

        Node(
            package='primer_paquete',
            executable='server',
            name='nodo_envia'
        ),

        Node(
            package='primer_paquete',
            executable='client',
            name='nodo_recibe'
        )

    ])
