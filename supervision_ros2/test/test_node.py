import unittest
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from vision_msgs.msg import Detection2DArray
from cv_bridge import CvBridge
import numpy as np
import time

class TestSupervisionNode(unittest.TestCase):

    def setUp(self):
        rclpy.init()
        self.test_node = Node('test_node')
        self.bridge = CvBridge()
        self.annotated_image_received = False
        self.detections_received = False

    def tearDown(self):
        self.test_node.destroy_node()
        rclpy.shutdown()

    def annotated_image_callback(self, msg):
        self.annotated_image_received = True

    def detections_callback(self, msg):
        self.detections_received = True

    def test_node_pub_sub(self):
        # Create publishers and subscribers
        image_publisher = self.test_node.create_publisher(Image, '/image_raw', 10)
        self.test_node.create_subscription(
            Image, '/image_annotated', self.annotated_image_callback, 10)
        self.test_node.create_subscription(
            Detection2DArray, '/detections', self.detections_callback, 10)

        # Create a dummy image
        dummy_image = np.zeros((480, 640, 3), dtype=np.uint8)
        img_msg = self.bridge.cv2_to_imgmsg(dummy_image, "bgr8")

        # Give some time for the publisher to be ready
        time.sleep(1)

        # Publish the image
        image_publisher.publish(img_msg)

        # Spin for a while to let the message be processed
        end_time = time.time() + 5.0
        while time.time() < end_time:
            rclpy.spin_once(self.test_node, timeout_sec=0.1)
            if self.annotated_image_received and self.detections_received:
                break

        # Assert that messages were received
        self.assertTrue(self.annotated_image_received, "Did not receive annotated image")
        self.assertTrue(self.detections_received, "Did not receive detections")

if __name__ == '__main__':
    unittest.main()
