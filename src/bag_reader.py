import numpy as np
import rosbag2_py

from sensor_msgs.msg import Image
from rclpy.serialization import deserialize_message


def read_depth_frames(bag_path, depth_topic):
    reader = rosbag2_py.SequentialReader()

    storage_options = rosbag2_py.StorageOptions(
        uri=bag_path,
        storage_id="sqlite3"
    )
    converter_options = rosbag2_py.ConverterOptions(
        input_serialization_format="cdr",
        output_serialization_format="cdr"
    )

    reader.open(storage_options, converter_options)

    frames = []

    while reader.has_next():
        topic, data, _ = reader.read_next()
        if topic != depth_topic:
            continue

        # ✅ Correct ROS2 deserialization
        msg = deserialize_message(data, Image)

        # ---- DEPTH DECODING ----
        if msg.encoding == "16UC1":
            depth = np.frombuffer(msg.data, dtype=np.uint16).astype(np.float32)
            depth *= 0.001  # mm → meters
        elif msg.encoding == "32FC1":
            depth = np.frombuffer(msg.data, dtype=np.float32)
        else:
            raise ValueError(f"Unsupported depth encoding: {msg.encoding}")

        depth = depth.reshape(msg.height, msg.width)

        # ---- POINT CLOUD CREATION ----
        h, w = depth.shape
        fx = fy = 525.0  # reasonable default
        cx = w / 2.0
        cy = h / 2.0

        xs, ys = np.meshgrid(np.arange(w), np.arange(h))
        z = depth
        x = (xs - cx) * z / fx
        y = (ys - cy) * z / fy

        points = np.stack((x, y, z), axis=-1)
        points = points.reshape(-1, 3)

        frames.append(points)

    return frames

