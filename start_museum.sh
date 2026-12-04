#!/usr/bin/env bash
# Start the Leet Robotics museum with the TurtleBot3, all in one terminal.
# These are the same steps as the Intro to ROS2 course (Module 6, Lesson 3). Ctrl+C stops everything.
#
# Needs ~/museum_world.sdf, which you make in the course lesson "The TurtleBot3".
# If the course's TurtleBot3 model is missing from ~/turtlebot3_burger, this downloads it.
set -u
cd ~

if [ ! -f ~/museum_world.sdf ]; then
  echo "Missing ~/museum_world.sdf. Make it in the Intro to ROS2 lesson \"The TurtleBot3\","
  echo "or use the arena instead:  cd arena && ros2 launch ./sim.launch.py"
  exit 1
fi

if [ ! -f ~/turtlebot3_burger/turtlebot3_burger.sdf ]; then
  echo "Downloading the TurtleBot3 model..."
  tmp=$(mktemp -d)
  wget -q -O "$tmp/tb3.zip" https://media.leetrobotics.com/courses/intro-to-ros2/turtlebot3_burger.zip &&
    unzip -q "$tmp/tb3.zip" -d "$tmp" || { echo "Download failed."; exit 1; }
  sdf=$(find "$tmp" -name turtlebot3_burger.sdf | head -1)
  [ -n "$sdf" ] || { echo "turtlebot3_burger.sdf is not in the download."; exit 1; }
  mv "$(dirname "$sdf")" ~/turtlebot3_burger
fi

trap 'kill 0' EXIT   # Ctrl+C stops every process started below

gz sim -r -s ~/museum_world.sdf &                 # Gazebo with the museum
gz-launch websocket.gzlaunch &                    # lets the Simulation panel show it
sleep 8
ros2 run ros_gz_sim create -world museum_world -name turtlebot3 -x 0 -y 8 -z 0.1 \
  -file ~/turtlebot3_burger/turtlebot3_burger.sdf  # put the TurtleBot3 in the museum
ros2 run ros_gz_bridge parameter_bridge \
  /scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan \
  /cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist \
  /odom@nav_msgs/msg/Odometry[gz.msgs.Odometry &  # Gazebo <-> ROS 2

echo
echo "The museum is running. Click Connect in the Simulation panel."
echo "Now open a second terminal:  python3 obstacle_avoider.py      (Ctrl+C here stops everything)"
wait
