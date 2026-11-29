from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch_ros.actions import Node


def generate_launch_description():
    pkg_name = "sist_alertatemp_volcan"

    sensorat1 = Node(
        package=pkg_name,
        executable="sensorat1",
        output="screen",
    )

    lectorsensor = Node(
        package=pkg_name,
        executable="lectorsensor",
        output="screen",
    )

    central_alert_node = Node(
        package=pkg_name,
        executable="central_alert_node",
        output="screen",
    )

    status_service_client = Node(
        package=pkg_name,
        executable="status_service_client",
        output="screen",
    )

    sensor_cleanup_server = Node(
        package=pkg_name,
        executable="sensor_cleanup_server",
        output="screen",
    )

    sensor_cleanup_client = Node(
        package=pkg_name,
        executable="sensor_cleanup_client",
        output="screen",
    )

    # Pequeña pausa para que los nodos arranquen antes de abrir rqt_graph
    rqt_node_graph = TimerAction(
        period=2.0,
        actions=[
            ExecuteProcess(
                cmd=["rqt_graph"],
                output="screen",
            )
        ],
    )

    return LaunchDescription([
        sensorat1,
        lectorsensor,
        central_alert_node,
        status_service_client,
        sensor_cleanup_server,
        sensor_cleanup_client,
        rqt_node_graph,
    ])
