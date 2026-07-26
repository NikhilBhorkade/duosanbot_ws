import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    # 1. Locate the packages and files
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')
    pkg_core = get_package_share_directory('duosanbot_core')
    
    # 2. Define the path to your parameters and map
    # Ensure your map file (my_room_map.yaml) is in the 'maps' folder
    params_file = os.path.join(pkg_core, 'params', 'nav2_params.yaml')
    map_file = os.path.join(pkg_core, 'maps', 'my_room_map.yaml')

    # 3. Launch the official Nav2 bringup
    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(nav2_bringup_dir, 'launch', 'bringup_launch.py')
            ),
            launch_arguments={
                'map': map_file,
                'params_file': params_file,
                'use_sim_time': 'False'  # Essential for real hardware
            }.items()
        )
    ])
