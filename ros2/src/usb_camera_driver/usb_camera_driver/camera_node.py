import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


def csi_pipeline(sensor_id, width, height, fps, flip_method):
    # Capture the IMX219's full 1640x1232 binned mode (keeps the whole 160 deg field of view)
    # and let the Jetson's ISP scale it down to the published size.
    return (
        f'nvarguscamerasrc sensor-id={sensor_id} ! '
        f'video/x-raw(memory:NVMM), width=1640, height=1232, framerate={fps}/1 ! '
        f'nvvidconv flip-method={flip_method} ! '
        f'video/x-raw, width={width}, height={height}, format=BGRx ! '
        'videoconvert ! video/x-raw, format=BGR ! '
        'appsink drop=true max-buffers=1'
    )


class CameraPublisher(Node):
    def __init__(self):
        # The name 'camera_publisher' here is just a default,
        # the launch file will override it.
        super().__init__('camera_publisher')

        # 1. Declare the parameters with default values
        # csi_sensor_id >= 0: CSI camera on the Jetson (IMX219) through GStreamer
        # csi_sensor_id < 0: USB camera at /dev/video<video_device>
        self.declare_parameter('csi_sensor_id', -1)
        self.declare_parameter('video_device', 0)
        self.declare_parameter('image_topic', 'camera/image_raw')
        self.declare_parameter('frame_id', 'camera')
        self.declare_parameter('width', 640)
        self.declare_parameter('height', 480)
        self.declare_parameter('fps', 30)
        self.declare_parameter('flip_method', 0)   # nvvidconv: 0 none, 2 rotate 180 (camera mounted upside down)

        # 2. Read the parameters from the launch file
        csi_sensor_id = self.get_parameter('csi_sensor_id').get_parameter_value().integer_value
        video_device = self.get_parameter('video_device').get_parameter_value().integer_value
        image_topic = self.get_parameter('image_topic').get_parameter_value().string_value
        self.frame_id = self.get_parameter('frame_id').get_parameter_value().string_value
        width = self.get_parameter('width').get_parameter_value().integer_value
        height = self.get_parameter('height').get_parameter_value().integer_value
        fps = self.get_parameter('fps').get_parameter_value().integer_value
        flip_method = self.get_parameter('flip_method').get_parameter_value().integer_value

        # 3. Use the dynamic variables
        self.publisher_ = self.create_publisher(Image, image_topic, 10)
        if csi_sensor_id >= 0:
            self.cap = cv2.VideoCapture(csi_pipeline(csi_sensor_id, width, height, fps, flip_method), cv2.CAP_GSTREAMER)
            source = f'CSI sensor {csi_sensor_id}'
        else:
            self.cap = cv2.VideoCapture(video_device)
            source = f'/dev/video{video_device}'
        if not self.cap.isOpened():
            self.get_logger().error(f'Could not open {source}')

        self.bridge = CvBridge()
        self.timer = self.create_timer(1.0 / fps, self.timer_callback)

        self.get_logger().info(f'Started {source} publishing to {image_topic}')

    def timer_callback(self):
        # Capture the frame from the camera hardware
        ret, frame = self.cap.read()

        if ret:
            # Translate the NumPy array into a ROS 2 Image message.
            # The stamp is what the stereo synchronizer in object_tracker matches on.
            msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.header.frame_id = self.frame_id
            self.publisher_.publish(msg)
        else:
            self.get_logger().warn('Failed to capture frame from hardware')

    def destroy_node(self):
        # Clean up the camera port when shutting down
        self.cap.release()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    camera_publisher = CameraPublisher()

    try:
        rclpy.spin(camera_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        camera_publisher.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
