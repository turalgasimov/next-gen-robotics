#!/usr/bin/env python3
"""Next-Gen Robotics: the museum robot explores without crashing.

1. Start the museum simulation with the TurtleBot3, the way the Leet Robotics course does.
2. Check the topic names and types:  ros2 topic list -t
   You need /scan [sensor_msgs/msg/LaserScan] and /cmd_vel. If yours differ, change the settings below.
3. Run:  python3 obstacle_avoider.py
   Nothing moves yet. Fill in the TODOs together.
"""
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from geometry_msgs.msg import Twist, TwistStamped
from sensor_msgs.msg import LaserScan

# ---- Settings: check them with `ros2 topic list -t` ----
SCAN_TOPIC = '/scan'
CMD_TOPIC = '/cmd_vel'
CMD_TYPE = Twist          # use TwistStamped if /cmd_vel shows [geometry_msgs/msg/TwistStamped]

# ---- Behaviour: tune these! (TurtleBot3 Burger tops out at 0.22 m/s) ----
SAFE = 0.5     # meters: if something is closer than this in front, stop and turn
SPEED = 0.15   # forward speed, m/s
TURN = 0.8     # turning speed, rad/s (positive = left)


class ObstacleAvoider(Node):
    def __init__(self):
        super().__init__('obstacle_avoider')
        self.scan = None

        # TODO 1: subscribe to the LiDAR.
        #   topic SCAN_TOPIC, message type LaserScan, callback self.on_scan, QoS qos_profile_sensor_data
        #   hint: self.create_subscription(MessageType, topic, callback, qos_profile_sensor_data)

        # TODO 2: create a publisher for velocity commands.
        #   topic CMD_TOPIC, message type CMD_TYPE, queue size 10
        #   hint: self.create_publisher(MessageType, topic, 10)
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
            angle = (angle + 180) % 360 - 180   # TurtleBot3 scans go 0..360 deg; make them -180..180
            if from_deg <= angle <= to_deg and s.range_min < r < s.range_max:
                best = min(best, r)
        return best

    def send(self, cmd):
        """Publish a Twist (wrapped in a TwistStamped if the robot expects one)."""
        if CMD_TYPE is TwistStamped:
            stamped = TwistStamped()
            stamped.header.stamp = self.get_clock().now().to_msg()
            stamped.twist = cmd
            cmd = stamped
        self.pub.publish(cmd)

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

        self.send(cmd)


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
            node.send(Twist())   # stop the robot when you press Ctrl+C, or it keeps driving
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
