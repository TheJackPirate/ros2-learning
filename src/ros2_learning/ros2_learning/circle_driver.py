from __future__ import annotations

from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node


class CircleDriver(Node):
    def __init__(self) -> None:
        super().__init__('circle_driver')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.tick)
        self.get_logger().info('circle_driver started')

    def tick(self) -> None:
        msg = Twist()
        msg.linear.x = 2.0
        msg.angular.z = 1.0
        self.pub.publish(msg)


def main(args: list[str] | None = None) -> None:
    rclpy.init(args=args)
    node = CircleDriver()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
