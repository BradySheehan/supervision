import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from vision_msgs.msg import Detection2DArray, Detection2D, BoundingBox2D, ObjectHypothesisWithPose
from cv_bridge import CvBridge
import cv2
import numpy as np
import supervision as sv
from ultralytics import YOLO

class SupervisionNode(Node):
    def __init__(self):
        super().__init__('supervision_node')
        self.bridge = CvBridge()
        self.model = YOLO('yolov8s.pt')
        self.box_annotator = sv.BoxAnnotator()

        self.subscription = self.create_subscription(
            Image,
            '/image_raw',
            self.image_callback,
            10)
        self.image_publisher = self.create_publisher(Image, '/image_annotated', 10)
        self.detection_publisher = self.create_publisher(Detection2DArray, '/detections', 10)

    def image_callback(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        except Exception as e:
            self.get_logger().error('Failed to convert image: %s' % str(e))
            return

        results = self.model(cv_image)[0]
        detections = sv.Detections.from_ultralytics(results)

        annotated_frame = self.box_annotator.annotate(
            scene=cv_image.copy(),
            detections=detections
        )

        detection_array_msg = self.to_detection_array_msg(detections, msg.header)
        self.detection_publisher.publish(detection_array_msg)

        try:
            annotated_msg = self.bridge.cv2_to_imgmsg(annotated_frame, "bgr8")
            annotated_msg.header = msg.header
            self.image_publisher.publish(annotated_msg)
        except Exception as e:
            self.get_logger().error('Failed to convert annotated image: %s' % str(e))

    def to_detection_array_msg(self, detections, header):
        detection_array = Detection2DArray()
        detection_array.header = header

        for det in detections.xyxy:
            detection = Detection2D()
            detection.header = header

            box = BoundingBox2D()
            box.center.x = (det[0] + det[2]) / 2.0
            box.center.y = (det[1] + det[3]) / 2.0
            box.size_x = det[2] - det[0]
            box.size_y = det[3] - det[1]
            detection.bbox = box

            hypothesis = ObjectHypothesisWithPose()
            # The class_id in supervision is an integer.
            # We will assume it maps to a string name if available, otherwise just use the number.
            # For this example, we don't have the class names.
            # hypothesis.hypothesis.class_id = str(detections.class_id[i]) if detections.class_id is not None else ""
            # Let's leave it empty for now, as we don't have class names.

            detection.results.append(hypothesis)
            detection_array.detections.append(detection)

        return detection_array

def main(args=None):
    rclpy.init(args=args)
    node = SupervisionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
