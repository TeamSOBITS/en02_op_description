# en02_op_description

Robot-agnostic ROS 2 description of the [Westwood Robotics EN02-OP](https://github.com/Westwood-Robotics/EN02-OP)
three-finger hand: xacro macros, meshes, ros2_control joints, Gazebo friction, a robot descriptor, and the floating
rig `en02_op_floating` (hands without a robot, for teleoperated data collection). Robots include it and add only their
own mount (adapter); e.g. `sobit_home_description/urdf/hand/en02_op.urdf.xacro`.

License: GPL-3.0 (derived from EN02-OP). Robot packages that include these macros at build time stay under their own
license; a combined URDF/USD/MJCF that bundles these meshes is a derived work.

## Install

```bash
cd ~/<ws>/src
git clone -b jazzy-devel https://github.com/TeamSOBITS/en02_op_description.git
cd en02_op_description && bash install.sh   # clones sobits_robot_descriptor and sobits_sim_worlds, rosdep
cd ../.. && colcon build --symlink-install
```

## Files

| File | Macro | Notes |
|---|---|---|
| `urdf/en02_op.macro.xacro` | `en02_op_hand prefix side parent *origin effort_ratio:=1.0 transmissions:=true camera:=true tcp:=true mesh_dir joint_type:=fixed` | root `<prefix>_cmc_link` (`joint_type:=floating`: a free body posed by the simulator); joints `<prefix>_finger_{l_mcp,l_pip,l_dip,r_mcp,r_pip,r_dip,c_mcp,c_ip}_joint`; `r_mcp` mimics `l_mcp` (2/3-finger switching gear); tips `<prefix>_finger_{l,r,c}_tip_link`; TCP `<prefix>_end_effector_link` (UMI convention, x = approach) |
| `urdf/en02_op.ros2_control.xacro` | `en02_op_ros2_control_joints prefix side sim:=false dxl_id_base:=0` | `<joint>` entries only; the host writes the `<ros2_control>`/`<hardware>` block. Servo ids base+1..7 = l_mcp, l_pip, l_dip, c_mcp, c_ip, r_pip, r_dip |
| `urdf/en02_op_camera.xacro` | `en02_op_camera prefix side mesh_dir` | wrist camera (from `en02_op_hand camera:=true`): `<prefix>_camera_base_link` on `<prefix>_cmc_link` -> `<prefix>_camera_link` -> `<prefix>_camera_optical_frame` (ROS optical); per-build mount pose |
| `urdf/en02_op.transmission.xacro` | `en02_op_transmission prefix` | position transmissions (from `en02_op_hand transmissions:=true`) |
| `urdf/en02_op.gazebo.xacro` | `en02_op_gazebo prefix mu:=2.0`, `en02_op_camera_gazebo prefix topic hfov:=1.85097 width:=640 height:=480 rate:=30` | finger contact friction; gz camera of the wrist module (640x480, 30 fps) |
| `urdf/floating_mount.xacro` | `floating_mount prefix mount parent travel:=2.0` | `fixed`, or 6 virtual joints `<prefix>_float_{x,y,z,roll,pitch,yaw}_joint` |
| `urdf/en02_op_standalone.urdf.xacro` | args `side`, `prefix`, `mount`, `hardware` (`none`/`mock`/`gz`/`dynamixel`), `controllers_yaml`, `port`, `dxl_id_base:=60` | one hand on `world` |
| `urdf/en02_op_floating.urdf.xacro` | args `hand_left_type`/`hand_right_type` (`en02_op`/`none`), `hardware`, `head_camera`, ... | the floating rig (below) |
| `config/en02_op.robot.yaml` | | [sobits_robot_descriptor](https://github.com/TeamSOBITS/sobits_robot_descriptor) of one hand: groups `hand_<side>` (states `initial`/`open`/`close`, 2-finger mode), wrist cameras, TCP; robots reference it through `end_effectors` |
| `config/en02_op_floating.robot.yaml` | | descriptor of the floating rig (`base_frame: base_footprint`, head camera) |

```bash
ros2 launch en02_op_description display.launch.py side:=right mount:=floating
```

## Floating rig (`en02_op_floating`)

Both hands and a head camera, no robot body, driven by [sobits_teleop](https://github.com/TeamSOBITS/sobits_teleop)
(`robot_name:=en02_op_floating`). In a simulator each hand root and the head camera are free bodies posed by the
simulator's pose drive (targets `<ns>/hand_<side>/pose_target`, `<ns>/head_camera/pose_target` in `base_footprint`).

```bash
# world and rig in one simulator (gz | mujoco | isaac); --show-args lists the arguments
ros2 launch en02_op_description sim_minimal.launch.py simulator:=mujoco
# the rig alone: simulator:=none (real servos on port_left / port_right, hands fixed to world) or mock
ros2 launch en02_op_description robot.launch.py simulator:=mock
```

`hand_left_type` / `hand_right_type` (`en02_op` | `none`) select the sides. MuJoCo and Isaac spawn the hands exported by
urdf2usd_ros `export_end_effectors.py` (`<asset_root>/<mjcf|usd>/end_effectors/en02_op_<side>/`).

## Notes

- The wrist camera (ELP-USBGS1200P01-H120 on the SOBIT camera mount, meshes in `meshes/camera/`, moved from sobit_home_description) belongs to the hand: a robot without a hand has no wrist camera. Per-unit calibrations stay with the robot.

- Fingertip frames `<prefix>_finger_{l,r,c}_tip_link` sit on the collision-box centre line at the mesh end (from the STLs, within 1 mm).
