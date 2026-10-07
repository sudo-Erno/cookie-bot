import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import Twist
from cv_bridge import CvBridge
import message_filters
import cv2
import numpy as np
# import your_custom_yolo_model

class ObjectTracker(Node):
    def __init__(self):
        super().__init__('object_tracker_node')
        self.bridge = CvBridge()
        
        # 1. The Publisher: Sends velocity commands to your NEMA serial bridge
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # 2. The Subscribers: Listen to both cameras
        self.sub_left = message_filters.Subscriber(self, Image, '/camera_left/image_raw')
        self.sub_right = message_filters.Subscriber(self, Image, '/camera_right/image_raw')
        
        # 3. The Synchronizer: Matches frames that arrive within 0.05 seconds of each other
        self.ts = message_filters.ApproximateTimeSynchronizer(
            [self.sub_left, self.sub_right], queue_size=10, slop=0.05)
        self.ts.registerCallback(self.sync_callback)
        
        self.get_logger().info("Perception node running. Regulating stepper velocity.")

    def sync_callback(self, msg_left, msg_right):
        # Convert ROS Image messages back to OpenCV formats
        frame_left = self.bridge.imgmsg_to_cv2(msg_left, "bgr8")
        frame_right = self.bridge.imgmsg_to_cv2(msg_right, "bgr8")
        
        # --- INSERT YOLO/OBJECT DETECTION HERE ---
        # Example: bbox, center_x, area = your_custom_yolo_model.detect(frame_left)
        
        # For demonstration, let's assume we detected an object and got these values:
        object_detected = True
        center_x = 320.0  # Center of a 640px wide image
        bbox_area = 15000 # Size of the object in pixels (represents distance)
        
        # --- REGULATE SPIN VELOCITY ---
        twist = Twist()
        
        if object_detected:
            # 1. Forward Velocity (Linear X)
            # If the bounding box is small (far away), spin motors faster. 
            # If the box is large (close), decrease spin velocity to slow down.
            target_speed = 0.5 - (bbox_area / 100000.0) 
            twist.linear.x = max(0.0, float(target_speed)) # Never go backwards
            
            # 2. Steering Velocity (Angular Z)
            # Calculate how far the object is from the center of the camera
            error_x = (640.0 / 2.0) - center_x 
            
            # Regulate differential spin to center the chassis on the target
            # (Positive Z spins the right motor faster, Negative Z spins the left)
            twist.angular.z = float(error_x * 0.005) 
        else:
            # Stop NEMA motors if nothing is detected
            twist.linear.x = 0.0
            twist.angular.z = 0.0
            
        # Publish the speed command
        self.cmd_vel_pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = ObjectTracker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
