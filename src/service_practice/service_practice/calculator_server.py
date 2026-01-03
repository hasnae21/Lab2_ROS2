#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from service_practice.srv import Calculator

class CalculatorServer(Node):
    def __init__(self):
        super().__init__('calculator_server')

        # Create the service
        self.srv = self.create_service(
            Calculator,
            'calculator',
            self.callback
        )

        self.get_logger().info("Calculator Service Ready!")

    def callback(self, request, response):
        a = request.a
        b = request.b
        op = request.operation.lower()

        if op == "add":
            response.result = a + b
            response.message = "Addition done"
        elif op == "sub":
            response.result = a - b
            response.message = "Subtraction done"
        elif op == "mul":
            response.result = a * b
            response.message = "Multiplication done"
        elif op == "div":
            if b == 0:
                response.result = 0.0
                response.message = "Error: division by zero"
            else:
                response.result = a / b
                response.message = "Division done"
        else:
            response.result = 0.0
            response.message = "Unknown operation"

        return response


def main(args=None):
    rclpy.init(args=args)
    node = CalculatorServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
