#!/usr/bin/env python3
"""Next-Gen Robotics: don't crash.

Terminal 1:  ros2 launch ./sim.launch.py        (Gazebo opens with the arena and the robot)
Terminal 2:  python3 obstacle_avoider.py
Terminal 3:  python3 referee.py                 (tells you if you passed)

The robot has a LiDAR that measures the distance to everything around it, 360 times per turn.
Right now the robot does nothing. Fill in the TODOs so it explores the room without crashing.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

SAFE = 0.6     # meters: if something is closer than this in front, stop and turn. Tune it!
SPEED = 0.3    # forward speed, m/s
TURN = 1.0     # turning speed, rad/s (positive = left)


class ObstacleAvoider(Node):
    def __init__(self):
        super().__init__('obstacle_avoider')
        self.scan = None

        # TODO 1: subscribe to the LiDAR.
        #   topic '/scan', message type LaserScan, callback self.on_scan, queue size 10
        #   hint: self.create_subscription(MessageType, 'topic', callback, 10)

        # TODO 2: create a publisher for velocity commands.
        #   topic '/cmd_vel', message type Twist, queue size 10
        #   hint: self.create_publisher(MessageType, 'topic', 10)
        self.pub = None

        self.create_timer(0.1, self.tick)  # run tick() 10 times a second

    def on_scan(self, msg):
        self.scan = msg

    def distance(self, from_deg, to_deg):
        """Closest obstacle between two angles. 0 deg = straight ahead, +90 = left, -90 = right."""
        s = self.scan
        best = math.inf
        for i, r in enumerate(s.ranges):
            angle = math.degrees(s.angle_min + i * s.angle_increment)
            if from_deg <= angle <= to_deg and s.range_min < r < s.range_max:
                best = min(best, r)
        return best

    def tick(self):
        if self.scan is None or self.pub is None:
            return  # no LiDAR data yet, or no publisher yet (TODO 1 and 2)

        cmd = Twist()
        cmd.linear.x = SPEED

        # TODO 3: look ahead with self.distance(-30, 30).
        #   Closer than SAFE? Stop and turn on the spot: cmd.linear.x = 0.0 and cmd.angular.z = TURN
        #   Otherwise keep driving straight.

        # BONUS (TODO 4): turn towards the side with more space.
        #   Compare self.distance(30, 90) (left) with self.distance(-90, -30) (right),
        #   and use +TURN for left or -TURN for right.

        self.pub.publish(cmd)


def main():
    # Handle Ctrl+C ourselves, so the stop command below can still be sent.
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)
    node = ObstacleAvoider()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node.pub is not None:
            node.pub.publish(Twist())   # stop the robot when you press Ctrl+C, or it keeps driving
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
