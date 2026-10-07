import rclpy
from rclpy.node import Node
import struct

class LidarTestNode(Node):
    def __init__(self):
        super().__init__('lidar_test_node')
        self.HEADER = 0x54
        self.VER_LEN = 0x2C
        self.POINT_PER_PACK = 12
        
        self.get_logger().info("Starting FHL-LD20 LiDAR Packet Test...")
        self.test_hex_string()

    def parse_packet(self, packet_bytes):
        if len(packet_bytes) != 47:
            self.get_logger().error(f"Invalid packet length: {len(packet_bytes)}. Expected 47.")
            return None

        if packet_bytes[0] != self.HEADER or packet_bytes[1] != self.VER_LEN:
            self.get_logger().error("Invalid header bytes.")
            return None

        radar_speed_raw = struct.unpack('<H', packet_bytes[2:4])[0]
        start_angle_raw = struct.unpack('<H', packet_bytes[4:6])[0]
        end_angle_raw = struct.unpack('<H', packet_bytes[42:44])[0]
        timestamp = struct.unpack('<H', packet_bytes[44:46])[0]
        crc8 = packet_bytes[46]

        radar_speed = radar_speed_raw       
        start_angle = start_angle_raw / 100.0 
        end_angle = end_angle_raw / 100.0     

        angle_diff = end_angle - start_angle
        if angle_diff < 0:
            angle_diff += 360.0
            
        step = angle_diff / (self.POINT_PER_PACK - 1)

        points = []
        for i in range(self.POINT_PER_PACK):
            offset = 6 + (i * 3)
            distance = struct.unpack('<H', packet_bytes[offset:offset+2])[0]
            intensity = packet_bytes[offset+2]
            
            point_angle = start_angle + (step * i)
            if point_angle >= 360.0:
                point_angle -= 360.0
                
            points.append({
                'angle': round(point_angle, 2),
                'distance_mm': distance,
                'intensity': intensity
            })

        return {
            'speed_deg_s': radar_speed,
            'start_angle': start_angle,
            'end_angle': end_angle,
            'timestamp_ms': timestamp,
            'crc': crc8,
            'points': points
        }
        
    def test_hex_string(self):
        # The exact hex string from the FHL-LD20 documentation
        hex_string = "54 2C 68 08 AB 7E E0 00 E4 DC 00 E2 D9 00 E5 D5 00 E3 D3 00 E4 D0 00 E9 CD 00 E4 CA 00 E2 C7 00 E9 C5 00 E5 C2 00 E5 C0 00 E5 BE 82 3A 1A 50"
        packet = bytes.fromhex(hex_string)
        
        result = self.parse_packet(packet)
        if result:
            self.get_logger().info(f"Radar Speed: {result['speed_deg_s']} deg/s")
            self.get_logger().info(f"Start Angle: {result['start_angle']} deg")
            self.get_logger().info(f"End Angle:   {result['end_angle']} deg")
            
            for idx, pt in enumerate(result['points']):
                self.get_logger().info(
                    f"Point {idx+1:02d}: Angle {pt['angle']:6.2f}° | "
                    f"Distance {pt['distance_mm']:4d} mm | "
                    f"Intensity {pt['intensity']}"
                )

def main(args=None):
    rclpy.init(args=args)
    node = LidarTestNode()
    
    # Since this is a static test and not a continuous serial stream, 
    # we don't need rclpy.spin(node). We just destroy it after it prints.
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
