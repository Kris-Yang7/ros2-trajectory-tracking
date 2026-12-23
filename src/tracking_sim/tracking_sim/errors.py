import math


def wrap_to_pi(angle: float) -> float:
    """把角度归一到 [-pi, pi)。"""
    return (angle + math.pi) % (2.0*math.pi) - math.pi


def circle_errors(x: float, y: float, theta: float,
                  cx: float = 0.0, cy: float = 0.5,
                  radius: float = 0.5, ccw: bool = True):
    """机器人位姿 (x, y, theta) 相对参考圆的有符号误差。

    返回 (e_y, e_psi)：
      e_y   : 径向偏差，圆外为正、圆内为负，单位 m
      e_psi : 参考切向航向 - 机器人航向，归一到 [-pi, pi)，单位 rad
    """
    #phi = 圆心到机器人的方向角
    phi = math.atan2(y - cy, x - cx)

    dist = math.hypot(x - cx, y - cy)
    e_y = dist - radius

    #theta_ref = 参考切向航向
    if ccw:
        theta_ref = phi + math.pi / 2.0
    else:
        theta_ref = phi - math.pi / 2.0

    e_psi = wrap_to_pi(theta_ref - theta)

    return e_y, e_psi

