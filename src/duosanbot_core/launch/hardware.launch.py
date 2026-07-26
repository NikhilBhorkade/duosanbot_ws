import os
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from launch.substitutions import Command

def generate_launch_description():
    urdf_path = os.path.join(
        get_package_share_directory('duosanbot_core'),
        'urdf',
        'robot.urdf.xacro'
    )

    ydlidar_params_path = os.path.join(
        get_package_share_directory('ydlidar_ros2_driver'),
        'params',
        'ydlidar.yaml'
    )

    return LaunchDescription([
        # 1. micro-ROS Agent
        ExecuteProcess(
            cmd=['ros2', 'run', 'micro_ros_agent', 'micro_ros_agent', 'serial', '--dev', '/dev/ttyACM0'],
            output='screen',
            name='micro_ros_agent'
        ),
        
        # 2. LiDAR Driver
        Node(
            package='ydlidar_ros2_driver',
            executable='ydlidar_ros2_driver_node',
            name='ydlidar_ros2_driver_node',
            parameters=[ydlidar_params_path], 
            output='screen'
        ),
        
        # 3. Robot State Publisher (Broadcasts the robot's structure)
	Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': Command(['xacro ', urdf_path])
            }]
         ),

        # 4. Joint State Publisher (Prevents TF tree warnings)
        Node(
            package='joint_state_publisher',
            executable='joint_state_publisher',
            name='joint_state_publisher',
            output='screen'
        )
    ])
