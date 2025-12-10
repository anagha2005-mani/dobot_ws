import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger
from pydobot import Dobot


class DobotNode(Node):
    def __init__(self):
        super().__init__('dobot_node')

        self.port = "/dev/ttyACM0"
        self.device = Dobot(port=self.port)
        self.get_logger().info("✅ Dobot connected via ROS on /dev/ttyACM0")

        self.home_srv = self.create_service(Trigger, 'dobot_home', self.home_callback)
        self.xp_srv = self.create_service(Trigger, 'dobot_x_plus', self.x_plus_callback)
        self.xm_srv = self.create_service(Trigger, 'dobot_x_minus', self.x_minus_callback)
        self.yp_srv = self.create_service(Trigger, 'dobot_y_plus', self.y_plus_callback)
        self.ym_srv = self.create_service(Trigger, 'dobot_y_minus', self.y_minus_callback)
        self.zp_srv = self.create_service(Trigger, 'dobot_z_plus', self.z_plus_callback)
        self.zm_srv = self.create_service(Trigger, 'dobot_z_minus', self.z_minus_callback)

    def home_callback(self, request, response):
        self.device.move_to(200, 0, 30, 0, wait=True)
        response.success = True
        response.message = "Moved to Home"
        return response

    def x_plus_callback(self, request, response):
        x, y, z, r, *_ = self.device.pose()
        self.device.move_to(x + 10, y, z, r, wait=True)
        response.success = True
        response.message = "X+ moved"
        return response

    def x_minus_callback(self, request, response):
        x, y, z, r, *_ = self.device.pose()
        self.device.move_to(x - 10, y, z, r, wait=True)
        response.success = True
        response.message = "X- moved"
        return response

    def y_plus_callback(self, request, response):
        x, y, z, r, *_ = self.device.pose()
        self.device.move_to(x, y + 10, z, r, wait=True)
        response.success = True
        response.message = "Y+ moved"
        return response

    def y_minus_callback(self, request, response):
        x, y, z, r, *_ = self.device.pose()
        self.device.move_to(x, y - 10, z, r, wait=True)
        response.success = True
        response.message = "Y- moved"
        return response

    def z_plus_callback(self, request, response):
        x, y, z, r, *_ = self.device.pose()
        self.device.move_to(x, y, z + 10, r, wait=True)
        response.success = True
        response.message = "Z+ moved"
        return response

    def z_minus_callback(self, request, response):
        x, y, z, r, *_ = self.device.pose()
        new_z = z - 10
        if new_z < -60:
            new_z = -60
        self.device.move_to(x, y, new_z, r, wait=True)
        response.success = True
        response.message = "Z- moved"
        return response


def main(args=None):
    rclpy.init(args=args)
    node = DobotNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

