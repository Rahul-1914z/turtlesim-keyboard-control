import sys
import select
import termios
import tty

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class TurtleKeyboardController(Node):

    def __init__(self):
        super().__init__('turtle_keyboard_controller')

        self.publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        self.timer = self.create_timer(0.1, self.publish_velocity)

        self.linear_speed = 2.0
        self.angular_speed = 2.0

        self.current_command = 's'

        self.settings = termios.tcgetattr(sys.stdin)

        self.get_logger().info(
            'Turtle Keyboard Controller Started'
        )

        self.get_logger().info(
            'Press A = Forward'
        )

        self.get_logger().info(
            'Press R = Rotate'
        )

        self.get_logger().info(
            'Press S = Stop'
        )

        self.get_logger().info(
            'Press Q = Quit'
        )

    def get_key(self):
        tty.setraw(sys.stdin.fileno())

        key = ''

        if select.select([sys.stdin], [], [], 0.1)[0]:
            key = sys.stdin.read(1)

        termios.tcsetattr(
            sys.stdin,
            termios.TCSADRAIN,
            self.settings
        )

        return key

    def publish_velocity(self):

        key = self.get_key().lower()

        if key == 'a':
            self.current_command = 'a'

        elif key == 'r':
            self.current_command = 'r'

        elif key == 's':
            self.current_command = 's'

        elif key == 'q':
            self.stop_robot()
            rclpy.shutdown()
            return

        msg = Twist()

        if self.current_command == 'a':
            msg.linear.x = self.linear_speed
            msg.angular.z = 0.0

        elif self.current_command == 'r':
            msg.linear.x = 0.0
            msg.angular.z = self.angular_speed

        else:
            msg.linear.x = 0.0
            msg.angular.z = 0.0

        self.publisher.publish(msg)

    def stop_robot(self):

        msg = Twist()

        msg.linear.x = 0.0
        msg.angular.z = 0.0

        self.publisher.publish(msg)

    def destroy_node(self):

        self.stop_robot()

        termios.tcsetattr(
            sys.stdin,
            termios.TCSADRAIN,
            self.settings
        )

        super().destroy_node()


def main(args=None):

    rclpy.init(args=args)

    node = TurtleKeyboardController()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
