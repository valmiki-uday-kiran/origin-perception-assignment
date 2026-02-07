import os
import numpy as np

from bag_reader import read_depth_frames
from segmentation import segment_cuboid
from plane_fitting import extract_planes
from geometry import angle_between_normals, estimate_rotation_axis


def select_cuboid_plane(planes):
    """
    Selects the most likely cuboid face:
    - Rejects large planes (walls)
    - Chooses the largest remaining plane
    """
    if not planes:
        return None

    valid = [p for p in planes if p["area"] < 0.5]
    if not valid:
        return None

    return max(valid, key=lambda p: p["area"])


def main():
    print("[DEBUG] Script started")

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    bag_path = os.path.join(base_dir, "data", "depth.db3")
    output_dir = os.path.join(base_dir, "outputs")
    os.makedirs(output_dir, exist_ok=True)

    depth_topic = "/depth"

    print("[INFO] Reading depth frames...")
    depth_frames = read_depth_frames(bag_path, depth_topic)

    print(f"[INFO] Processing {len(depth_frames)} frames")

    prev_normal = None
    normals = []
    angles = []
    areas = []

    for i, depth_points in enumerate(depth_frames):
        print(f"[INFO] Frame {i}")

        # Segment cuboid region
        cuboid_points = segment_cuboid(depth_points)

        if cuboid_points.shape[0] < 150:

            print("  [WARN] Not enough cuboid points, skipping frame")
            continue

        # Plane fitting
        planes = extract_planes(cuboid_points)
        print(f"  Detected planes: {len(planes)}")

        plane = select_cuboid_plane(planes)
        if plane is None:
            print("  [WARN] No suitable cuboid plane found")
            continue

        normal = plane["normal"]
        area = plane["area"]

        areas.append(area)
        normals.append(normal)

        # Angle computation
        if prev_normal is not None:
            angle = angle_between_normals(prev_normal, normal)
            angles.append(angle)
            print(f"  Angle: {angle:.2f} deg | Area: {area:.4f} m^2")
        else:
            print(f"  Area: {area:.4f} m^2")

        prev_normal = normal

    # Save results
    csv_path = os.path.join(output_dir, "results.csv")
    with open(csv_path, "w") as f:
        f.write("frame,area,angle_deg\n")
        for i in range(len(areas)):
            angle = angles[i - 1] if i > 0 and i - 1 < len(angles) else ""
            f.write(f"{i},{areas[i]},{angle}\n")

    print(f"[INFO] Saved results to {csv_path}")

    # Estimate rotation axis
    if len(normals) >= 2:
        axis = estimate_rotation_axis(normals)
        axis_path = os.path.join(output_dir, "axis_of_rotation.txt")
        with open(axis_path, "w") as f:
            f.write(str(axis))
        print(f"[INFO] Estimated rotation axis: {axis}")
    else:
        print("[WARN] Not enough frames to estimate rotation axis")


if __name__ == "__main__":
    main()

