from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    # 1. Declaramos la variable para la terminal con valor por defecto '7'
    numero_arg = DeclareLaunchArgument(
        'numero_entrada',
        default_value='7',
        description='El numero que enviara el publicador'
    )

    return LaunchDescription([
        numero_arg,
        
        # 2. Nodo publicador
        Node(
            package='p2pkg',
            executable='pub', 
            name='nodopub_ejercicio2',
            arguments=[LaunchConfiguration('numero_entrada')] 
        ),
        
        # 3. Nodo suscriptor
        Node(
            package='p2pkg',
            executable='sub', 
            name='nodosub_ejercicio2'
        )
    ])
