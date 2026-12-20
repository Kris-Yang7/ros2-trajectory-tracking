import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')          # 无窗口后端，直接存图（WSL 环境友好）
import matplotlib.pyplot as plt
import numpy as np

CSV_PATH = Path('data') / 'odom_log.csv'
OUT_PATH = Path('docs') / 'images' / 'w2_circle_trajectory.png'


def main() -> None:
    ts, xs, ys, yaws = [], [], [], []
    with open(CSV_PATH) as f:
        for row in csv.DictReader(f):
            ts.append(float(row['t']))
            xs.append(float(row['x']))
            ys.append(float(row['y']))
            yaws.append(float(row['yaw']))

    ts, xs, ys, yaws = map(np.array, (ts, xs, ys, yaws))

    cx = np.mean(xs)
    cy = np.mean(ys)

    r = np.hypot(xs - cx, ys - cy)
    r_mean = np.mean(r)
    r_std = np.std(r)
    r_min = np.min(r)
    r_max = np.max(r)
    print(f"半径统计：mean={r_mean:.3f}, std={r_std:.3f}, min={r_min:.3f}, max={r_max:.3f}")

    yaw_u = np.unwrap(yaws)
    delta_yaw = yaw_u[-1] - yaw_u[0]
    turns = delta_yaw / (2 * math.pi)
    duration = ts[-1] - ts[0]
    if abs(turns) > 1e-6:
        period = duration / abs(turns)
    else:
        period = np.nan
    print(f"总转角：{delta_yaw:.3f} rad，圈数：{turns:.3f}，时长：{duration:.3f} s，周期：{period:.3f} s")

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(xs, ys, label='odom trajectory')
    ax.scatter([cx], [cy], c='r', marker='+', label='estimated center')
    ax.set_aspect('equal')
    ax.set_xlabel('x [m]')
    ax.set_ylabel('y [m]')
    ax.set_title('Diff-drive circle (v=0.2 m/s, w=0.4 rad/s)')
    ax.grid(True)
    ax.legend()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PATH, dpi=150)


if __name__ == '__main__':
    main()