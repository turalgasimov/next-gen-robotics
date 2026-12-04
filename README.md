# Next-Gen Robotics: make a robot explore without crashing

Starter code from the **Next-Gen Robotics** seminar by Khazar Robotics, Khazar University, 4 December 2026.

A TurtleBot3 robot has a 360° LiDAR: a laser that spins and measures the distance to everything around it. Your job is to write the ROS 2 node that turns those distances into driving commands. When you're done, the robot explores a museum on its own without hitting anything.

You'll practise the core ideas of ROS 2:

- a **node** (`obstacle_avoider.py`)
- **subscribing** to a topic (`/scan`, the LiDAR)
- **publishing** to a topic (`/cmd_vel`, the wheels)
- a **sense, plan, act** loop that runs 10 times a second

## What you need

- A free [Leet Robotics](https://www.leetrobotics.com) account. Its browser workspace has ROS 2 Jazzy and Gazebo, so there's nothing to install.
- Or a Linux computer with ROS 2 Jazzy and Gazebo Harmonic (`ros-jazzy-ros-gz`).

## Get the code

```bash
git clone https://github.com/turalgasimov/next-gen-robotics
cd next-gen-robotics
```

## Start a robot

Pick one:

**A. The museum robot.** Use this if you've done the Leet Robotics *Intro to ROS2* course up to the lesson "The TurtleBot3" (you need `~/museum_world.sdf`).

```bash
./start_museum.sh            # terminal 1: Gazebo, the museum, the TurtleBot3 and the ROS 2 bridge
```

Click **Connect** in the Simulation panel to watch it.

**B. The arena.** This works anywhere and needs nothing else: a small room that comes with its own robot.

```bash
cd arena
ros2 launch ./sim.launch.py  # terminal 1
```

Then, in a **second terminal** in the same folder:

```bash
python3 obstacle_avoider.py
```

Nothing moves yet. Fixing that is your mission.

## Your mission

Open `obstacle_avoider.py` and fill in the TODOs in order. After each one, stop your code with `Ctrl+C` (the robot stops too) and run it again.

| TODO | What you add | What you should see |
|---|---|---|
| 1 | Subscribe to the LiDAR on `/scan` | Nothing yet. Your code now gets 360 distances several times a second. |
| 2 | Publish driving commands on `/cmd_vel` | The robot drives straight into the nearest wall. |
| 3 | Obstacle ahead? Stop and turn on the spot. Otherwise drive. | The robot explores without hitting anything. |
| 4 (bonus) | Turn towards the side with more space | Smarter turns, and less spinning in corners. |

Already written for you:

- `distance(from_deg, to_deg)` returns the closest obstacle between two angles. `0` is straight ahead, `+90` is left and `-90` is right. So `distance(-30, 30)` looks ahead, `distance(30, 90)` looks left, and `distance(-90, -30)` looks right.
- `SAFE`, `SPEED` and `TURN` at the top are yours to tune.
- `send(cmd)` publishes your command, and Ctrl+C sends a stop command before the program exits.

In the arena you can also run `python3 referee.py` in a third terminal. It watches for 60 seconds and prints `PASS` or `CRASH`.

## See what the robot sees

- `ros2 topic list -t` shows every topic and its message type.
- `ros2 topic echo /scan --once` prints one LiDAR scan: 360 distances in meters.
- In **Foxglove** (in the Leet workspace), add a panel for `/scan` to watch the LiDAR live.

## Stuck?

- `NameError` or `AttributeError`: check the spelling and the capital letters, for example `LaserScan`, `Twist`, `self.on_scan`.
- The robot doesn't move: did TODO 2 replace `self.pub = None`? Does `ros2 topic list -t` show `/cmd_vel`? Is the simulation still running?
- The robot won't stop: `ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{}"`
- It still bumps into things: make `SAFE` bigger, or `SPEED` smaller.

## Keep going

- Make it follow a wall, or drive towards the most open direction.
- The free *Intro to ROS2* course on [Leet Robotics](https://www.leetrobotics.com) builds this museum robot from scratch.
- Official ROS 2 tutorials: [docs.ros.org/en/jazzy](https://docs.ros.org/en/jazzy/Tutorials.html).

`turtlesim/` holds a simpler version of the same idea, for a computer without Gazebo. See `turtlesim/README.md`.
