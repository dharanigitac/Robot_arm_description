import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # Find the package directory
    robot_arm_description_path = get_package_share_directory('robot_arm_description')
    
    # Path to the URDF file
    urdf_file_path = os.path.join(robot_arm_description_path, 'urdf', 'robot_arm.urdf')
    
    # Launch the robot state publisher node to read the URDF
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': open(urdf_file_path).read()}]
    )

    # Launch the joint state publisher GUI node to move the joints
    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui'
    )

    # Launch RViz2 to visualize the robot
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen'
    )

    # Return the launch description
    return LaunchDescription([
        robot_state_publisher_node,
        joint_state_publisher_gui_node,
        rviz_node
    ])
