# -*- coding: utf-8 -*-
"""提取二体轨迹。P315/PDF327，代码行 1..2。"""

from data._blocks import load_block

solve_two_body = load_block("8.2.3-4").solve_two_body


def get_two_body_orbits(two_body_sol):
    r1_sol = two_body_sol[:, :3]
    r2_sol = two_body_sol[:, 3:6]
    return r1_sol, r2_sol


if __name__ == "__main__":
    print("轨迹数组：", [orbit.shape for orbit in get_two_body_orbits(solve_two_body())])
