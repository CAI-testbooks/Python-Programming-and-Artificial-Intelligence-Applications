# -*- coding: utf-8 -*-
"""跟踪路径。P334–P335/PDF346–PDF347，代码行 1..65。"""

import math
from collections import deque
from data.robot_demo import DemoRobot
from data._blocks import load_block

demo_path = load_block("8.3.2-3").demo_path


def gobypath(self, path=None, dtheta=math.pi / 16, dv=1, e0=0.01, e1=0.5):
    if dtheta <= 0 or dv <= 0 or e0 < 0 or e1 < 0:
        raise ValueError("转角和步长须为正，允许误差须非负。")
    if path is not None:
        self.pathtask = deque(path)
        self.taskenable = bool(self.pathtask)
    if not self.taskenable:
        return False, None

    sx, sy, syaw = self.posexy[:, 0]
    while self.pathtask:
        gx, gy = self.pathtask[0]
        distance = math.hypot(gx - sx, gy - sy)
        if distance > e1:
            break
        self.pathtask.popleft()
    if not self.pathtask:
        self.taskenable = False
        return False, None

    yaw = math.atan2(gy - sy, gx - sx)
    dyaw = self.yawtopi(yaw - syaw)
    if abs(dyaw) > e0:
        return True, self.do_u(0, math.copysign(min(abs(dyaw), dtheta), dyaw))
    return True, self.do_u(min(distance, dv), 0)


if __name__ == "__main__":
    x, y = demo_path()
    if not x:
        raise RuntimeError("演示地图未找到路径。")
    robot = DemoRobot(x[0], y[0])
    active, _ = gobypath(robot, zip(x, y), e1=0.05)
    steps = 0
    while active and steps < 1000:
        active, _ = gobypath(robot, e1=0.05)
        steps += 1
    if active or math.hypot(robot.posexy[0, 0] - x[-1], robot.posexy[1, 0] - y[-1]) > 0.05:
        raise RuntimeError("机器人未到达目标。")
    print(f"{steps} 步，终点位姿 {robot.posexy[:, 0]}")
