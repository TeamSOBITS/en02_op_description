# en02_op_description

Robot-agnostic ROS 2 description of the [Westwood Robotics EN02-OP](https://github.com/Westwood-Robotics/EN02-OP)
three-finger hand: xacro macros, meshes, ros2_control joints, Gazebo friction. Robots include it and add only their
own mount (adapter); e.g. `sobit_home_description/urdf/hand/en02_op.urdf.xacro`.

License: GPL-3.0 (derived from EN02-OP). Robot packages that include these macros at build time stay under their own
license; a combined URDF/USD/MJCF that bundles these meshes is a derived work.

## Files

| File | Macro | Notes |
|---|---|---|
| `urdf/en02_op.macro.xacro` | `en02_op_hand prefix side parent *origin effort_ratio:=1.0 transmissions:=true camera:=true` | root `<prefix>_cmc_link`; joints `<prefix>_finger_{l_mcp,l_pip,l_dip,r_mcp,r_pip,r_dip,c_mcp,c_ip}_joint`; `r_mcp` mimics `l_mcp` (2/3-finger switching gear); tips `<prefix>_finger_{l,r,c}_tip_link` |
| `urdf/en02_op.ros2_control.xacro` | `en02_op_ros2_control_joints prefix side sim:=false dxl_id_base:=0` | `<joint>` entries only; the host writes the `<ros2_control>`/`<hardware>` block. Servo ids base+1..7 = l_mcp, l_pip, l_dip, c_mcp, c_ip, r_pip, r_dip |
| `urdf/en02_op_camera.xacro` | `en02_op_camera prefix side mesh_dir` | wrist camera (from `en02_op_hand camera:=true`): `<prefix>_camera_base_link` on `<prefix>_cmc_link` -> `<prefix>_camera_link` -> `<prefix>_camera_optical_frame` (ROS optical); per-build mount pose |
| `urdf/en02_op.gazebo.xacro` | `en02_op_gazebo prefix mu:=2.0`, `en02_op_camera_gazebo prefix topic` | finger contact friction; gz camera of the wrist module (640x480, 30 fps) |
| `urdf/floating_mount.xacro` | `floating_mount prefix mount parent travel:=2.0` | `fixed`, or 6 virtual joints `<prefix>_float_{x,y,z,roll,pitch,yaw}_joint` |
| `urdf/en02_op_standalone.urdf.xacro` | args `side`, `prefix`, `mount` | one hand on `world` |

```bash
ros2 launch en02_op_description display.launch.py side:=right mount:=floating
```

## Notes

- The wrist camera (ELP-USBGS1200P01-H120 on the SOBIT camera mount, meshes in `meshes/camera/`, moved from sobit_home_description) belongs to the hand: a robot without a hand has no wrist camera. Per-unit calibrations stay with the robot.

- Fingertip frames `<prefix>_finger_{l,r,c}_tip_link` sit on the collision-box centre line at the mesh end (from the STLs, within 1 mm).
