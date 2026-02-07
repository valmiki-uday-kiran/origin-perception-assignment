import numpy as np
from config import RANSAC_ITERS, PLANE_THRESH, MIN_PLANE_POINTS


def fit_plane_ransac(points):
    """
    Fits a single plane using RANSAC.
    Plane equation: ax + by + cz + d = 0
    """
    best_inliers = []
    best_normal = None
    best_d = None

    num_points = points.shape[0]
    if num_points < 3:
        return None, None, []

    for _ in range(RANSAC_ITERS):
        ids = np.random.choice(num_points, 3, replace=False)
        p1, p2, p3 = points[ids]

        normal = np.cross(p2 - p1, p3 - p1)
        norm = np.linalg.norm(normal)
        if norm < 1e-6:
            continue

        normal /= norm
        d = -np.dot(normal, p1)

        distances = np.abs(points @ normal + d)
        inliers = np.where(distances < PLANE_THRESH)[0]

        if len(inliers) > len(best_inliers):
            best_inliers = inliers
            best_normal = normal
            best_d = d

    return best_normal, best_d, best_inliers


def compute_plane_area(points, normal):
    """
    Estimates plane area by projecting points onto the plane
    and computing the bounding box area in plane coordinates.
    """
    # Create orthonormal basis on the plane
    normal = normal / np.linalg.norm(normal)

    # Pick arbitrary vector not parallel to normal
    tmp = np.array([1, 0, 0]) if abs(normal[0]) < 0.9 else np.array([0, 1, 0])
    u = np.cross(normal, tmp)
    u /= np.linalg.norm(u)
    v = np.cross(normal, u)

    # Project points to 2D plane coordinates
    coords_2d = np.column_stack((points @ u, points @ v))

    min_xy = coords_2d.min(axis=0)
    max_xy = coords_2d.max(axis=0)

    area = np.prod(max_xy - min_xy)
    return area


def extract_planes(points):
    """
    Extracts multiple planes and computes their physical area.
    Rejects large background planes.
    """
    remaining_points = points.copy()
    planes = []

    while remaining_points.shape[0] > MIN_PLANE_POINTS:
        normal, d, inliers = fit_plane_ransac(remaining_points)

        if normal is None or len(inliers) < MIN_PLANE_POINTS:
            break

        plane_points = remaining_points[inliers]
        area = compute_plane_area(plane_points, normal)

        # 🔴 HARD PHYSICAL REJECTION (this is the key fix)
        if area > 0.5:  # m² — wall-sized
            mask = np.ones(len(remaining_points), dtype=bool)
            mask[inliers] = False
            remaining_points = remaining_points[mask]
            continue

        planes.append({
            "normal": normal,
            "d": d,
            "points": plane_points,
            "area": area
        })

        # Remove inliers
        mask = np.ones(len(remaining_points), dtype=bool)
        mask[inliers] = False
        remaining_points = remaining_points[mask]

    return planes

