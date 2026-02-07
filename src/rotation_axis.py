
import numpy as np

def estimate_rotation_axis(normals):
    axes = []

    for i in range(len(normals) - 1):
        axis = np.cross(normals[i], normals[i+1])
        if np.linalg.norm(axis) > 1e-6:
            axes.append(axis / np.linalg.norm(axis))

    return np.mean(axes, axis=0)
