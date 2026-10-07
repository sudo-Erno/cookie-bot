
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class CameraPublisher(Node):
    def __init__(self):
        # The name 'camera_publisher' here is just a default, 
        # the launch file will override it.
        super().__init__('camera_publisher')
        
        # 1. Declare the parameters with default values
        self.declare_parameter('video_device', 0)
        self.declare_parameter('image_topic', 'camera/image_raw')
        
        # 2. Read the parameters from the launch file
        video_device = self.get_parameter('video_device').get_parameter_value().integer_value
        image_topic = self.get_parameter('image_topic').get_parameter_value().string_value
        
        # 3. Use the dynamic variables
        self.publisher_ = self.create_publisher(Image, image_topic, 10)
        self.cap = cv2.VideoCapture(video_device)
        
        self.bridge = CvBridge()
        self.timer = self.create_timer(0.033, self.timer_callback)
        
        self.get_logger().info(f'Started port {video_device} publishing to {image_topic}')
    def timer_callback(self):
        # Capture the frame from the camera hardware
        ret, frame = self.cap.read()
        
        if ret:
            # Translate the NumPy array into a ROS 2 Image message
            msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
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
