#!/usr/bin/env python3
"""Next-Gen Robotics: don't hit the wall.

Terminal 1:  ros2 run turtlesim turtlesim_node
Terminal 2:  python3 wall_bouncer.py
Terminal 3:  python3 referee.py        (tells you if you passed)

The turtle lives in a box about 11 x 11 meters. x and y go from 0 to 11.
Right now it drives straight into the wall. Fix the TODOs so it never does.
"""
import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

WALL = 11.09   # size of the turtlesim box, meters
SAFE = 1.5     # start turning when the wall ahead is closer than this. Tune it!
SPEED = 2.0    # forward speed, m/s
TURN = 2.0     # turning speed, rad/s


class WallBouncer(Node):
    def __init__(self):
        super().__init__('wall_bouncer')
        self.pose = None

        # TODO 1: subscribe to the turtle's position.
        #   topic '/turtle1/pose', message type Pose, callback self.on_pose, queue size 10
        #   hint: self.create_subscription(MessageType, 'topic', callback, 10)

        # TODO 2: create a publisher for velocity commands.
        #   topic '/turtle1/cmd_vel', message type Twist, queue size 10
        #   hint: self.create_publisher(MessageType, 'topic', 10)
        self.pub = None

        self.create_timer(0.1, self.tick)  # run tick() 10 times a second

    def on_pose(self, msg):
        self.pose = msg  # msg.x, msg.y, msg.theta (heading, radians)

    def wall_ahead(self):
        """A tiny 3-beam LiDAR: meters to the nearest wall straight ahead, 30 deg left or 30 deg right."""
        return min(self.beam(self.pose.theta + a) for a in (-0.5, 0.0, 0.5))

    def beam(self, angle):
        """Meters from the turtle to the wall along one laser beam."""
        p = self.pose
        dx, dy = math.cos(angle), math.sin(angle)
        hits = []
        if dx > 1e-6:
            hits.append((WALL - p.x) / dx)
        if dx < -1e-6:
            hits.append(-p.x / dx)
        if dy > 1e-6:
            hits.append((WALL - p.y) / dy)
        if dy < -1e-6:
            hits.append(-p.y / dy)
        return min(hits)

    def tick(self):
        if self.pose is None or self.pub is None:
            return  # no position yet, or no publisher yet (TODO 1 and 2)

        cmd = Twist()
        cmd.linear.x = SPEED

        # TODO 3: if the wall ahead is closer than SAFE, stop and turn on the spot:
        #   cmd.linear.x = 0.0 and cmd.angular.z = TURN
        #   Otherwise keep driving straight (cmd.angular.z = 0.0).
        #   hint: self.wall_ahead() gives you the distance

        self.pub.publish(cmd)

    # BONUS (TODO 4): write go_to_center() that drives to (5.5, 5.5) and stops there.
    #   angle_to_goal = math.atan2(goal_y - y, goal_x - x)
    #   error = angle_to_goal - theta, wrapped into -pi..pi:  math.atan2(math.sin(e), math.cos(e))
    #   turn proportional to the error, drive proportional to the distance, stop when close.


def main():
    rclpy.init()
    rclpy.spin(WallBouncer())


if __name__ == '__main__':
    main()
