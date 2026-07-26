import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_core = get_package_share_directory('duosanbot_core')
    
    return LaunchDescription([
        # 1. Hardware Stack
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(pkg_core, 'launch', 'hardware.launch.py'))
        ),

        # 2. EKF Node (The missing link!)
        Node(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_filter_node',
            output='screen',
            parameters=[os.path.join(pkg_core, 'params', 'ekf.yaml')]
        ),

        # 3. SLAM Toolbox
        Node(
            package='slam_toolbox',
            executable='async_slam_toolbox_node',
            name='slam_toolbox',
            output='screen',
            parameters=[os.path.join(pkg_core, 'params', 'mapper_params_online_async.yaml'), 
                        {'use_sim_time': False}]
        )
    ])
