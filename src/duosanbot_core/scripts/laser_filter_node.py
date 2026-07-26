#!/usr/bin/env python3
"""
scan_filtered.py — LiDAR pass-through for SLAM
================================================
Publishes filtered LiDAR data to /scan_filtered.
Rear arc (robot body) is blanked to avoid mapping artifacts.
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math

from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy


class LidarAngleFilter(Node):
    def __init__(self):
        super().__init__('lidar_angle_filter')

        # ✅ QoS FIX (match LiDAR driver)
        qos_profile = QoSProfile(
            reliability=QoSReliabilityPolicy.BEST_EFFORT,
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=10
        )

        # Subscriber
        self.subscription = self.create_subscription(
            LaserScan,
            'scan',
            self.listener_callback,
            qos_profile
        )

        # Publisher
        self.publisher_ = self.create_publisher(
            LaserScan,
            'scan_filtered',
            qos_profile
        )

        # Rear arc threshold (±90°)
        self.blank_angle_rad = math.radians(90.0)

        self.get_logger().info("Lidar Angle Filter Node Started")

    def listener_callback(self, msg):
        new_scan = LaserScan()

        # Copy metadata
        new_scan.header = msg.header
        new_scan.angle_min = msg.angle_min
        new_scan.angle_max = msg.angle_max
        new_scan.angle_increment = msg.angle_increment
        new_scan.time_increment = msg.time_increment
        new_scan.scan_time = msg.scan_time
        new_scan.range_min = msg.range_min
        new_scan.range_max = msg.range_max

        filtered_ranges = []
        filtered_intensities = [] if msg.intensities else []

        angle = msg.angle_min

        for i in range(len(msg.ranges)):
            # ✅ Blank rear (|angle| > 90°)
            if abs(angle) > self.blank_angle_rad:
                filtered_ranges.append(float('inf'))
                if msg.intensities:
                    filtered_intensities.append(0.0)
            else:
                filtered_ranges.append(msg.ranges[i])
                if msg.intensities:
                    filtered_intensities.append(msg.intensities[i])

            angle += msg.angle_increment

        new_scan.ranges = filtered_ranges

        if msg.intensities:
            new_scan.intensities = filtered_intensities

        self.publisher_.publish(new_scan)


def main(args=None):
    rclpy.init(args=args)
    node = LidarAngleFilter()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
