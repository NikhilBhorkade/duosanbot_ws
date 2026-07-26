from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_core = get_package_share_directory('duosanbot_core')
    ekf_config = os.path.join(pkg_core, 'params', 'ekf.yaml')

    return LaunchDescription([
        Node(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_filter_node',
            output='screen',
            parameters=[ekf_config],
            # This ensures EKF publishes the odom -> base_link transform
            remappings=[('/odometry/filtered', '/odom')]
        ),
    ])
