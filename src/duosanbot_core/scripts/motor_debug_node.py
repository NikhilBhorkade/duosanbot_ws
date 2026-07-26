#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class MotorDebugNode(Node):
    def __init__(self):
        super().__init__('motor_debug_node')
        # Subscribe to cmd_vel, the standard ROS 2 topic for movement
        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.listener_callback,
            10)
        self.get_logger().info('Motor Debugger Started. Waiting for commands...')

    def listener_callback(self, msg):
        linear_x = msg.linear.x
        angular_z = msg.angular.z
        
        # Verify the logic here: Print what the motor *should* be doing
        self.get_logger().info(f'Received Cmd: Linear={linear_x:.2f}, Angular={angular_z:.2f}')
        
        # LOGIC CHECK:
        # If linear_x > 0, motors should go Forward
        # If angular_z > 0, one wheel should be faster than the other
        if linear_x > 0:
            self.get_logger().info('LOGIC: Command motors to go FORWARD')
        elif angular_z != 0:
            self.get_logger().info('LOGIC: Command motors to TURN')

def main(args=None):
    rclpy.init(args=args)
    node = MotorDebugNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
