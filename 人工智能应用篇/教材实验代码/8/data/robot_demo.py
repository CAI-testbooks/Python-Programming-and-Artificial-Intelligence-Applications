from collections import deque
from dataclasses import dataclass
import math

import numpy as np
from scipy.spatial import KDTree


@dataclass
class PNode:
    x: float
    y: float
    cost: float
    parent_index: int


class Planner:
    N_SAMPLE = 100
    N_KNN = 10

    def is_collision(self, sx, sy, gx, gy, radius, tree):
        start = np.array([sx, sy])
        end = np.array([gx, gy])
        segment = end - start
        squared_length = segment @ segment
        indices = tree.query_ball_point((start + end) / 2, np.sqrt(squared_length) / 2 + radius)
        if not indices:
            return False
        offsets = tree.data[indices] - start
        if squared_length > 0:
            fractions = np.clip(offsets @ segment / squared_length, 0, 1)
            offsets = offsets - fractions[:, None] * segment
        return bool(np.any(np.linalg.norm(offsets, axis=1) <= radius))


def demo_map():
    coordinates = [
        (i, j)
        for i in range(11)
        for j in range(11)
        if i in (0, 10) or j in (0, 10) or (i == 5 and j < 7)
    ]
    points = np.array(coordinates)
    return points[:, 0], points[:, 1], KDTree(points)


class DemoRobot:
    def __init__(self, x=1, y=1):
        self.posexy = np.array([[x], [y], [0.0]], dtype=float)
        self.pathtask = deque()
        self.taskenable = False

    @staticmethod
    def yawtopi(yaw):
        return (yaw + math.pi) % (2 * math.pi) - math.pi

    def do_u(self, distance, yaw_delta):
        self.posexy[2, 0] = yaw = self.yawtopi(self.posexy[2, 0] + yaw_delta)
        self.posexy[0, 0] += distance * math.cos(yaw)
        self.posexy[1, 0] += distance * math.sin(yaw)
        return distance, yaw_delta
