cmake_minimum_required(VERSION 3.8)
project(duosanbot_core)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find dependencies
find_package(ament_cmake REQUIRED)

# 1. Install your static folders (Launch, URDF, Params, Maps, Rviz)
# These will go into the 'share' folder, which is where ROS 2 looks for them
install(DIRECTORY
  launch
  urdf
  params
  meshes
  model
  maps
  rviz
  DESTINATION share/${PROJECT_NAME}
)

# 2. Install Python scripts (if you have any)
# This makes sure they are executable and found by ROS 2
install(PROGRAMS
scripts/motor_debug_node.py
scripts/laser_filter_node.py
  DESTINATION lib/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
