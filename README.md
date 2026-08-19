# Turtlesim Keyboard Controller

A custom ROS 2 Python node for controlling the turtlesim robot using keyboard commands.

## Controls

A - Move forward continuously
R - Rotate continuously
S - Stop
Q - Quit

## Requirements

ROS 2 Jazzy
Ubuntu
turtlesim

## Build

cd ~/turtlesim_ws
colcon build --symlink-install

source install/setup.bash

## Run

ros2 run turtlesim turtlesim_node

ros2 run turtlesim_keyboard_control keyboard_controller
