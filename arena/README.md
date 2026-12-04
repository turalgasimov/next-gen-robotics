# Next-Gen Robotics: don't crash

A wheeled robot with a 360° LiDAR, in an 8 × 8 m room with walls, crates and pillars. Right now it just sits there. We'll fill in the TODOs together so it explores the room without crashing. Follow along in pairs if you like.

## Start

1. Go to [leetrobotics.com](https://www.leetrobotics.com), log in and start a workspace.
2. Open a terminal in the workspace and get this code:
   ```bash
   git clone https://github.com/turalgasimov/next-gen-robotics && cd next-gen-robotics/arena
   ```
3. **Terminal 1** starts the room and the robot. Gazebo opens with an orange robot in the room:
   ```bash
   ros2 launch ./sim.launch.py
   ```
4. **Terminal 2** runs your code:
   ```bash
   python3 obstacle_avoider.py
   ```
   Nothing moves yet. Fixing that is the mission.

## Mission

Open `obstacle_avoider.py` and fill in the TODOs in order. After each one, stop your code with `Ctrl+C` and run it again.

| TODO | What you add | What you should see |
|---|---|---|
| 1 | Subscribe to the LiDAR on `/scan` | Nothing yet. Your code now gets 360 distances, 10 times a second. |
| 2 | Publish on `/cmd_vel` | The robot drives straight into the wall. |
| 3 | Obstacle ahead? Stop and turn on the spot. Otherwise drive. | The robot explores the room without hitting anything. |
| 4 (bonus) | Turn towards the side with more space | Smarter turns, and less spinning in corners. |

`distance(from_deg, to_deg)` is already written for you. It returns the closest obstacle between two angles: `distance(-30, 30)` looks straight ahead, `distance(30, 90)` looks left, and `distance(-90, -30)` looks right.

## Did you pass?

While your code is running, open **Terminal 3**:

```bash
python3 referee.py
```

The referee watches the robot for 60 seconds. It prints `PASS` if the robot drove at least 3 m without touching anything, and `CRASH` if it hit something.

## See what the robot sees

- `ros2 topic echo /scan --once` prints one LiDAR scan.
- In **Foxglove** (preinstalled in the Leet workspace), connect to the robot and add a panel for `/scan` to watch the LiDAR live.
- `ros2 topic list` shows every channel. Try `ros2 topic echo /odom` while it drives.

## Stuck?

- `NameError` or `AttributeError`: check the spelling and the capital letters, for example `LaserScan`, `Twist`, `self.on_scan`.
- The robot doesn't move: did TODO 2 replace `self.pub = None`? Is Terminal 1 still running?
- It still bumps into things: make `SAFE` bigger, or `SPEED` smaller.
- To reset the robot, stop Terminal 1 with `Ctrl+C` and launch it again.

## Backup

If Gazebo won't start, `../turtlesim/` has the same kind of task with turtlesim. Run `ros2 run turtlesim turtlesim_node`, then `python3 ../turtlesim/wall_bouncer.py`.
