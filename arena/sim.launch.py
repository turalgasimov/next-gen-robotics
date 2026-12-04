"""Start the Next-Gen Robotics arena: Gazebo with the robot, plus the ROS 2 bridge.

    ros2 launch ./sim.launch.py

ROS topics after launch:
    /scan     sensor_msgs/LaserScan   the 360-degree LiDAR, 10 times a second
    /cmd_vel  geometry_msgs/Twist     send velocity commands here
    /odom     nav_msgs/Odometry       where the robot thinks it is
"""
import os

from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node

WORLD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'worlds', 'arena.sdf')
# HEADLESS=1 runs Gazebo without a window (for testing on a machine without a screen).
GZ = ['gz', 'sim', '-r', WORLD] if os.environ.get('HEADLESS') != '1' else ['gz', 'sim', '-s', '-r', '--headless-rendering', WORLD]


def generate_launch_description():
    return LaunchDescription([
        ExecuteProcess(cmd=GZ, output='screen'),
        Node(package='ros_gz_bridge', executable='parameter_bridge', output='screen', arguments=[
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
            '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
            '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
        ]),
    ])
