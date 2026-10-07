from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch_ros.actions import Node
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    
    # 1. Bring up the LiDAR and SLAM stack
    slam_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('ldlidar_stl_ros2'), 'launch', 'lidar_slam.launch.py'
        )])
    )
    
    # 2. Bring up both cameras
    cameras_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('usb_camera_driver'), 'launch', 'dual_camera.launch.py'
        )])
    )
    
    # 3. Bring up the custom ML perception node
    perception_node = Node(
        package='perception_control',
        executable='tracker_node',
        name='object_tracker',
        output='screen'
    )

    # Launch everything at once!
    return LaunchDescription([
        slam_launch,
        cameras_launch,
        perception_node
    ])
