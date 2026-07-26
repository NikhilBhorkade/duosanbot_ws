from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_core = get_package_share_directory('duosanbot_core')
    
    # 1. Declare the launch argument
    mode_arg = DeclareLaunchArgument('mode', default_value='mapping', 
                                    description='Mode: mapping or navigation')

    return LaunchDescription([
        mode_arg,

        # 2. Hardware (Always starts)
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(pkg_core, 'launch', 'hardware.launch.py'))
        ),

        # 3. Conditional: Mapping Mode
        IncludeLaunchDescription(
   	    PythonLaunchDescriptionSource(os.path.join(pkg_core, 'launch', 'mapping.launch.py')),
            launch_arguments={'use_sim_time': LaunchConfiguration('use_sim_time')}.items(), # Pass the value down
            condition=IfCondition(PythonExpression(["'", LaunchConfiguration('mode'), "' == 'mapping'"]))
        ),

        # 4. Conditional: Navigation Mode
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(pkg_core, 'launch', 'navigation.launch.py')),
            condition=IfCondition(PythonExpression(["'", LaunchConfiguration('mode'), "' == 'navigation'"]))
        ),
        
        # 5. Conditional: Localization (Start this with Navigation)
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(pkg_core, 'launch', 'localization.launch.py')),
            condition=IfCondition(PythonExpression(["'", LaunchConfiguration('mode'), "' == 'navigation'"]))
        )
    ])
