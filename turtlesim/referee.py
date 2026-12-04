#!/usr/bin/env python3
"""Referee: watches the turtle for 30 seconds and says PASS or CRASH.

Run it while turtlesim and your wall_bouncer.py are running:
    python3 referee.py
"""
import sys

import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose

WALL = 11.09
MARGIN = 0.1     # closer than this to a wall counts as a crash
SECONDS = 30.0


class Referee(Node):
    def __init__(self):
        super().__init__('referee')
        self.start = None
        self.moved = 0.0
        self.last = None
        self.result = None
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)

    def on_pose(self, p):
        now = self.get_clock().now().nanoseconds / 1e9
        if self.start is None:
            self.start = now
            print(f'Referee watching for {SECONDS:.0f} s...')
        if self.last:
            self.moved += abs(p.x - self.last.x) + abs(p.y - self.last.y)
        self.last = p
        if min(p.x, p.y, WALL - p.x, WALL - p.y) < MARGIN:
            self.result = f'CRASH at x={p.x:.1f}, y={p.y:.1f} after {now - self.start:.1f} s'
        elif now - self.start >= SECONDS:
            self.result = 'PASS: 30 s, no wall hits' if self.moved > 5 else 'NOT YET: the turtle is not moving'


def main():
    rclpy.init()
    ref = Referee()
    print('Waiting for /turtle1/pose (is turtlesim running?)')
    while rclpy.ok() and ref.result is None:
        rclpy.spin_once(ref, timeout_sec=0.5)
    print(ref.result)
    sys.exit(0 if ref.result.startswith('PASS') else 1)


if __name__ == '__main__':
    main()
