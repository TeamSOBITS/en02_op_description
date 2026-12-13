"""The floating rig with EN02-OP hands in any simulator: simulator:=gz | isaac | mujoco starts the world and the rig
(--show-args lists the arguments); sobits_teleop robot_name:=en02_op_floating then drives it. Built by
sobits_sim_worlds.sim_launch from include/robot_arguments.py, as every robot's sim_minimal."""
from sobits_sim_worlds import sim_launch as sl


def generate_launch_description():
    return sl.sim_minimal(sl.sibling(__file__, 'include/robot_arguments.py'))
