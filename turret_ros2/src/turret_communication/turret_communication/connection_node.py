import socket

import rclpy
from rclpy.node import Node


class ConnectionNode(Node):

    def __init__(self):
        super().__init__('connection_node')

        self.declare_parameter('host', '127.0.0.1')
        self.declare_parameter('port', 5000)
        self.declare_parameter('timeout', 4.0)

        self.host = self.get_parameter('host').value
        self.port = self.get_parameter('port').value
        self.timeout = self.get_parameter('timeout').value

        self.sock = None

        self.get_logger().info('Connection node initialised')

        self.connect()

    def connect(self):

        try:
            self.get_logger().info(
                f'Connecting to {self.host}:{self.port}'
            )

            self.sock = socket.create_connection(
                (self.host, self.port),
                timeout=self.timeout
            )

            self.get_logger().info('TCP connection established')

        except OSError as error:
            self.get_logger().error(
                f'Connection failed: {error}'
            )

            self.sock = None

    def disconnect(self):

        if self.sock is not None:
            self.sock.close()
            self.sock = None

            self.get_logger().info('TCP connection closed')


def main(args=None):

    rclpy.init(args=args)

    node = ConnectionNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.disconnect()
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()