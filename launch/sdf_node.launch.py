from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # Get the package directory
    package_dir = get_package_share_directory('skeleton_map')
    
    # Path to the parameter file (without config/ subdirectory since files are installed to share)
    params_file = os.path.join(package_dir, 'sdf_node_params.yaml')
    
    # SDF Node with parameters from YAML file
    sdf_node = Node(
        package='skeleton_map',
        executable='sdf_node',
        name='sdf_node',
        parameters=[params_file],
        output='screen'
    )
    
    # Odom Publisher Node
    odom_publisher = Node(
        package='skeleton_map',
        executable='odom_publisher',
        name='odom_publisher',
        output='screen'
    )
    
    return LaunchDescription([
        sdf_node,
        odom_publisher,
    ])

