cmake_minimum_required(VERSION 3.8)
project(skeleton_map)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(nav_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(visualization_msgs REQUIRED)
find_package(Eigen3 REQUIRED)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

# Include directories
include_directories(
  include
  ${EIGEN3_INCLUDE_DIR}
)

# Executable: SDF Node
add_executable(sdf_node
  src/main.cpp
  src/sdf_node.cpp
)

ament_target_dependencies(sdf_node
  rclcpp
  nav_msgs
  std_msgs
  sensor_msgs
  visualization_msgs
)

target_link_libraries(sdf_node ${EIGEN3_LIBRARIES})

# Executable: Odom Publisher (for testing)
add_executable(odom_publisher
  src/main_odom_publisher.cpp
)

ament_target_dependencies(odom_publisher
  rclcpp
  nav_msgs
)

# Install targets
install(TARGETS sdf_node odom_publisher
  DESTINATION lib/${PROJECT_NAME}
)

# Install config files (direct to share, not config/subdir)
install(FILES config/sdf_node_params.yaml
  DESTINATION share/${PROJECT_NAME}
)

# Install launch files
install(DIRECTORY launch/
  DESTINATION share/${PROJECT_NAME}
)

# Export dependencies
ament_export_dependencies(rclcpp nav_msgs std_msgs sensor_msgs visualization_msgs)

ament_package()
