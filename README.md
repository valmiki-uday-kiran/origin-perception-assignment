# Origin Perception Assignment

### Plane Detection & Rotation Axis Estimation from Depth Data

<p align="center">
  <img src="assets/run_terminal.png" width="90%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue.svg">
  <img src="https://img.shields.io/badge/ROS2-Bag%20Processing-orange.svg">
  <img src="https://img.shields.io/badge/Status-Completed-success.svg">
  <img src="https://img.shields.io/badge/Platform-Ubuntu%2024.04-purple.svg">
</p>

---

## Overview

This project implements a **depth-based perception pipeline** to analyze planar surfaces and estimate the **rotation axis of an observed object** using sequential depth frames stored in a ROS2 bag.

The solution is designed to be **modular, reproducible, and robust to noisy depth data**, with all geometric computations implemented from first principles.

---

## Table of Contents

* [Overview](#overview)
* [Core Concepts](#core-concepts)
* [Project Structure](#project-structure)
* [How to Run](#how-to-run)
* [Runtime Output](#runtime-output)
* [Generated Outputs](#generated-outputs)
* [Algorithm Pipeline](#algorithm-pipeline)
* [Configuration](#configuration)
* [Key Highlights](#key-highlights)
* [Notes](#notes)
* [Author](#author)

---

## Core Concepts

* 3D point cloud reconstruction from depth images
* Plane fitting using **RANSAC**
* Normal vector estimation
* Angle computation between planes
* Rotation axis estimation from temporal normals

---

## Project Structure

```text
origin_perception_assignment/
├── src/
│   ├── main.py
│   ├── bag_reader.py
│   ├── plane_fitting.py
│   ├── geometry.py
│   └── config.py
├── data/
│   └── depth.db3
├── outputs/
│   ├── results.csv
│   └── axis_of_rotation.txt
├── assets/
│   └── screenshots used in README
└── README.md
```

---

## How to Run

```bash
cd src
python3 main.py
```

---

## Runtime Output

<p align="center">
  <img src="assets/run_terminal.png" width="90%">
</p>

For each frame, the script reports:

1. Number of detected planes
2. Dominant plane area (m²)
3. Angle between major planes
4. Final estimated rotation axis

---

## Generated Outputs

### Output Directory

<p align="center">
  <img src="assets/outputs_ls.png" width="70%">
</p>

---

### results.csv

Stores per-frame geometric measurements.

<p align="center">
  <img src="assets/results_csv.png" width="80%">
</p>

**Columns**

* `frame` – frame index
* `area` – dominant plane area (m²)
* `angle_deg` – angle between plane normals

---

### axis_of_rotation.txt

Final estimated 3D rotation axis:

<p align="center">
  <img src="assets/rotation_axis.png" width="60%">
</p>

---

## Algorithm Pipeline

1. Read depth frames from ROS2 bag
2. Convert depth images to 3D point clouds
3. Extract multiple planes using RANSAC
4. Reject dominant background planes
5. Compute plane normals and surface areas
6. Track normal changes across frames
7. Estimate global rotation axis

---

## Configuration

Algorithm parameters can be tuned in `config.py`:

* RANSAC iterations
* Plane distance threshold
* Minimum plane size

---

## Key Highlights

* No external plane-fitting libraries
* Fully modular architecture
* Robust to noisy depth data
* Machine-readable outputs
* Designed for perception evaluation tasks

---

## Notes

* Tested on Ubuntu 24.04
* Implemented in Python 3
* Input data provided as a ROS2 `.db3` bag file

---

## Author

**Valmiki Uday Kiran**
Origin – Perception Assignment

