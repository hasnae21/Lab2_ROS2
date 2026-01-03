#!/usr/bin/env python3

import sys
import rclpy
from rclpy.node import Node
from service_practice.srv import Calculator

class CalculatorClient(Node):
    def __init__(self):
        super().__init__('calculator_client')
        self.client = self.create_client(Calculator, 'calculator')

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Waiting for calculator service...")

    def send_request(self, a, b, op):
        req = Calculator.Request()
        req.a = a
        req.b = b
        req.operation = op
        return self.client.call_async(req)


def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) != 4:
        print("Usage: ros2 run service_practice calculator_client <a> <b> <operation>")
        return

    a = int(sys.argv[1])
    b = int(sys.argv[2])
    op = sys.argv[3]

    node = CalculatorClient()
    future = node.send_request(a, b, op)

    rclpy.spin_until_future_complete(node, future)

    if future.result():
        resp = future.result()
        node.get_logger().info(
            f"Result: {resp.result} | Message: {resp.message}"
        )

    node.destroy_node()
    rclpy.shutdown()
