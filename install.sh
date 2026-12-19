#!/bin/bash

echo "╔══╣ Setup: EN02-OP description (STARTING) ╠══╗"

# Keep track of the current directory
DIR=`pwd`
cd ..

# The robot descriptor schema and the floating rig's sim plugins (sobits_sim_worlds clones the MuJoCo fork).
ros_packages=(
    "sobits_robot_descriptor"
    "sobits_sim_worlds"
)

for name in "${ros_packages[@]}"; do
    if [ -d "${name}" ]; then
        echo "Skipping clone: ${name} already exists."
    else
        echo "Cloning: ${name}"
        git clone --recurse-submodules -b $ROS_DISTRO-devel https://github.com/TeamSOBITS/${name}.git
    fi
    if [ -f ${name}/install.sh ]; then
        echo "Running install.sh in ${name}."
        (cd ${name} && bash install.sh)
    fi
done

# ROS dependencies declared in package.xml
if [ ! -f /etc/ros/rosdep/sources.list.d/20-default.list ]; then
    sudo rosdep init
fi
rosdep update
rosdep install -r -y -i --from-paths ${DIR}

# Go back to previous directory
cd ${DIR}

echo "╚══╣ Setup: EN02-OP description (FINISHED) ╠══╝"
