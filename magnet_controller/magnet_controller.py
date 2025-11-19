import rclpy
from rclpy.node import Node
from std_msgs.msg import String 
import RPi.GPIO as GPIO

class magnet_control(Node): ##creates node class
    def __init__(self):
        super().__init__("Magnet_Node")
        
        GPIO.setmode(GPIO.BCM) ## sets up the GPIO pins on the rasberry PI
        GPIO.setup(18, GPIO.OUT) ## chose GPIO 18 because its place on the board is close to the rasberry

        self.topic_subscription = self.create_subscription( #creates a subscription for the node
            String,
            "/magnet_controller",
            self.magnet_callback,
            10
        )

    def magnet_callback(self, msg: String):
        Toggle = msg.data
        if Toggle == 'on':
            GPIO.output(18, GPIO.HIGH)
            self.get_logger().info("Turning On")
        elif Toggle == 'off':
            GPIO.output(18, GPIO.LOW)
            self.get_logger().info("Turning Off")
        else:
            GPIO.output(18, GPIO.LOW)
            self.get_logger().warn("Unknown Command")


def main(args=None):
    rclpy.init(args=args)
    node = magnet_control()
    rclpy.spin(node)

            

