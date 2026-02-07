import numpy as np


def angle_between_normals(n1, n2):
    """
    Computes angle in degrees between two plane normals.
    """
    n1 = n1 / np.linalg.norm(n1)
    n2 = n2 / np.linalg.norm(n2)

    dot = np.clip(np.dot(n1, n2), -1.0, 1.0)
    angle_rad = np.arccos(dot)

    return np.degrees(angle_rad)


def estimate_rotation_axis(normals):
    """
    Estimates rotation axis from a sequence of plane normals
    using least-squares.

    The axis is the dominant direction orthogonal to
    normal differences.
    """
    normals = np.array(normals)

    if normals.shape[0] < 2:
        return None

    # Compute differences between consecutive normals
    diffs = np.diff(normals, axis=0)

    # Stack and perform SVD
    _, _, vh = np.linalg.svd(diffs)

    # Axis is direction of least variance
    axis = vh[-1]
    axis = axis / np.linalg.norm(axis)

    return axis

