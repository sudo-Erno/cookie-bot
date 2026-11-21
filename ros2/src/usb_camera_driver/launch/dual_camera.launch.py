from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    # Front stereo pair: 2 x IMX219-160 on the Jetson's CSI ports, 84 mm apart.
    # Left (+y, seen from behind the robot) on CAM0, right on CAM1.
    # For USB cameras instead: csi_sensor_id -1 and video_device 0 / 1.

    # Instance 1: Left Camera on CSI port CAM0
    left_camera = Node(
        package='usb_camera_driver',
        executable='camera_node',
        name='left_camera',          # Overrides the node name
        output='screen',
        parameters=[{
            'csi_sensor_id': 0,
            'image_topic': '/camera_left/image_raw',
            'frame_id': 'camera_left',
            'width': 640,            # object_tracker assumes 640 px wide frames
            'height': 480,
            'fps': 30,
        }]
    )

    # Instance 2: Right Camera on CSI port CAM1
    right_camera = Node(
        package='usb_camera_driver',
        executable='camera_node',
        name='right_camera',         # Overrides the node name
        output='screen',
        parameters=[{
            'csi_sensor_id': 1,
            'image_topic': '/camera_right/image_raw',
            'frame_id': 'camera_right',
            'width': 640,
            'height': 480,
            'fps': 30,
        }]
    )

    return LaunchDescription([
        left_camera,
        right_camera
    ])
