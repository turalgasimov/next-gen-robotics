#!/usr/bin/env python3
"""Referee: watches the robot for 60 seconds and says PASS or CRASH.

Run it while the simulation and your obstacle_avoider.py are running:
    python3 referee.py
"""
import math
import sys

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from sensor_msgs.msg import LaserScan

TOUCH = 0.22    # meters from the LiDAR: closer than this means the robot's body touches something
SECONDS = 60.0
MIN_TRAVEL = 3.0


class Referee(Node):
    def __init__(self):
        super().__init__('referee')
        self.start = None
        self.travel = 0.0
        self.last = None
        self.result = None
        self.create_subscription(LaserScan, '/scan', self.on_scan, 10)
        self.create_subscription(Odometry, '/odom', self.on_odom, 10)

    def now(self):
        return self.get_clock().now().nanoseconds / 1e9

    def on_odom(self, msg):
        p = msg.pose.pose.position
        if self.last:
            self.travel += math.hypot(p.x - self.last[0], p.y - self.last[1])
        self.last = (p.x, p.y)

    def on_scan(self, msg):
        if self.start is None:
            self.start = self.now()
            print(f'Referee watching for {SECONDS:.0f} s...')
        hits = [r for r in msg.ranges if msg.range_min < r < TOUCH]
        elapsed = self.now() - self.start
        if hits:
            self.result = f'CRASH after {elapsed:.1f} s ({min(hits):.2f} m from an obstacle)'
        elif elapsed >= SECONDS:
            self.result = (f'PASS: {SECONDS:.0f} s, {self.travel:.1f} m driven, no crashes' if self.travel >= MIN_TRAVEL
                           else f'NOT YET: the robot only drove {self.travel:.1f} m')


def main():
    rclpy.init()
    ref = Referee()
    print('Waiting for /scan (is the simulation running?)')
    while rclpy.ok() and ref.result is None:
        rclpy.spin_once(ref, timeout_sec=0.5)
    print(ref.result)
    sys.exit(0 if ref.result.startswith('PASS') else 1)


if __name__ == '__main__':
    main()
