from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():

    # 1. Start the LiDAR Hardware
    lidar_node = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('ldlidar_stl_ros2'), 'launch', 'ld06.launch.py' 
            # (Make sure this points to your specific ldlidar launch file)
        )])
    )

    # 2. Tell ROS where the LiDAR is (Centered on the "robot" base)
    static_tf = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='base_to_laser',
        arguments=['0', '0', '0', '0', '0', '0', 'base_link', 'base_laser']
    )

    # 3. Calculate movement mathematically using just the laser (RF2O)
    rf2o_node = Node(
        package='rf2o_laser_odometry',
        executable='rf2o_laser_odometry_node',
        name='rf2o_laser_odometry',
        output='screen',
        parameters=[{
            'laser_scan_topic' : '/scan',
            'odom_topic' : '/odom',
            'publish_tf' : True,
            'base_frame_id' : 'base_link',
            'odom_frame_id' : 'odom',
            'init_pose_from_topic' : '',
            'freq' : 20.0
        }]
    )

    # 4. Start SLAM Toolbox to draw the map
    slam_node = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[
            get_package_share_directory('slam_toolbox') + '/config/mapper_params_online_async.yaml',
            {'use_sim_time': False}
        ]
    )

    return LaunchDescription([
        lidar_node,
        static_tf,
        rf2o_node,
        slam_node
    ])
