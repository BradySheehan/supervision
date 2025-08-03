# supervision_ros2

ROS2 Humble wrapper for the [supervision](https://github.com/roboflow/supervision) computer vision library.

This package provides a ROS2 node that uses the `supervision` library to perform object detection on images received from a ROS topic. It then publishes the annotated images and the detection results to other ROS topics.

## Dependencies

This package requires the following dependencies:
- ROS2 Humble
- `supervision`
- `ultralytics`
- `torch`
- `torchvision`
- `opencv-python`

The Python dependencies will be installed automatically when building the package with `colcon`.

## Building

To build this package, place it in a ROS2 workspace, and then run `colcon build` from the root of the workspace.

```bash
# Example
cd ~/ros2_ws/src
git clone <this_repository_url>
cd ..
colcon build --packages-select supervision_ros2
```

## Running

To run the node, first source the workspace's `setup.bash` file, and then use the provided launch file:

```bash
. install/setup.bash
ros2 launch supervision_ros2 supervision.launch.py
```

Alternatively, you can run the node directly:

```bash
. install/setup.bash
ros2 run supervision_ros2 supervision_node
```

## Node

### `supervision_node`

#### Subscribed Topics

-   `/image_raw` ([sensor_msgs/msg/Image](http://docs.ros.org/en/api/sensor_msgs/html/msg/Image.html))
    -   The input image topic.

#### Published Topics

-   `/image_annotated` ([sensor_msgs/msg/Image](http://docs.ros.org/en/api/sensor_msgs/html/msg/Image.html))
    -   The input image with bounding boxes drawn on it.
-   `/detections` ([vision_msgs/msg/Detection2DArray](http://docs.ros.org/en/api/vision_msgs/html/msg/Detection2DArray.html))
    -   The detection results.
