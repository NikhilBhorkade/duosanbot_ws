import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    pkg_duosanbot_core = get_package_share_directory('duosanbot_core')
    nav2_params_path = os.path.join(pkg_duosanbot_core, 'params', 'nav2_params.yaml')
    map_path = os.path.join(pkg_duosanbot_core, 'map', 'my_room_map.yaml')
    
    nav2_launch_dir = os.path.join(get_package_share_directory('nav2_bringup'), 'launch')

    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(nav2_launch_dir, 'bringup_launch.py')),
            launch_arguments={
                'map': map_path,
                'use_sim_time': 'true',
                'params_file': nav2_params_path,
                'autostart': 'true'
            }.items()
        ),
    ])
