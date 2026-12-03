import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16

class Lisner(Node):
    def __init__(self):
        super().__init__("lisner")
        self.sub = self.create_subscription(Int16, "countup", self.cb, 10)


    def cb(self,msg):
        self.get_logger().info("Listen: %d" % msg.data)

def main():
    rclpy.init()
    node = Lisner()
    rclpy.spin(node)
