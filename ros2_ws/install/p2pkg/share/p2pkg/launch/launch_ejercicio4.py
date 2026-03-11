from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Nodo Publicador en el grupo
        Node(
            package='p2pkg',
            executable='pub',
            name='nodopub_ejercicio2',
            namespace='miGrupo',
            remappings=[
                ('/topic_ejercicio2', '/miGrupo/topic_ejercicio2')
            ]
        ),
        # Nodo Suscriptor en el grupo
        Node(
            package='p2pkg',
            executable='sub',
            name='nodosub_ejercicio2',
            namespace='miGrupo',
            remappings=[
                ('/topic_ejercicio2', '/miGrupo/topic_ejercicio2')
            ]
        )
    ])
