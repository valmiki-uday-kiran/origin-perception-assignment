# src/segmentation.py

import numpy as np

def segment_cuboid(pointcloud):
    """
    Conservative segmentation to keep cuboid points
    in sparse depth frames.
    """

    pc = pointcloud[np.isfinite(pointcloud).all(axis=1)]
    if pc.shape[0] == 0:
        return pc

    # Only remove very far points (wall)
    z = pc[:, 2]
    pc = pc[(z > 0.3) & (z < 1.5)]

    return pc

