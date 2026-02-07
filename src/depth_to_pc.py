
import numpy as np
from config import FX, FY, CX, CY

def depth_to_pointcloud(depth_img):
    h, w = depth_img.shape
    i, j = np.meshgrid(np.arange(w), np.arange(h))

    z = depth_img
    x = (i - CX) * z / FX
    y = (j - CY) * z / FY

    pc = np.stack((x, y, z), axis=-1)
    return pc.reshape(-1, 3)
