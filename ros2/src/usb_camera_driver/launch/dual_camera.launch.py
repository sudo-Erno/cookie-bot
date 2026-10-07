from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # Instance 1: Left Camera on port 0
    left_camera = Node(
        package='usb_camera_driver',
        executable='camera_node',
        name='left_camera',          # Overrides the node name
        output='screen',
        parameters=[{
            'video_device': 0,       # Targets /dev/video0
            'image_topic': '/camera_left/image_raw'
        }]
    )

    # Instance 2: Right Camera on port 1
    right_camera = Node(
        package='usb_camera_driver',
        executable='camera_node',
        name='right_camera',         # Overrides the node name
        output='screen',
        parameters=[{
            'video_device': 1,       # Targets /dev/video1
            'image_topic': '/camera_right/image_raw'
        }]
    )

    return LaunchDescription([
        left_camera,
        right_camera
    ])
