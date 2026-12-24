import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

CSV_PATH = Path('data') / 'error_log.csv'
OUT_PATH = Path('docs') / 'images' / 'w3_tracking_error.png'


def main() -> None:
    ts, eys, epsis = [], [], []
    with open(CSV_PATH) as f:
        for row in csv.DictReader(f):
            ts.append(float(row['t']))
            eys.append(float(row['e_y']))
            epsis.append(float(row['e_psi']))

    ts = np.array(ts)
    eys = np.array(eys)
    epsis = np.array(epsis)
    t_rel = ts - ts[0]

    rmse_y = np.sqrt(np.mean(eys**2))
    rmse_psi = np.sqrt(np.mean(epsis**2))

    print(f'RMSE e_y: {rmse_y:.3e} m')
    print(f'RMSE e_psi: {rmse_psi:.3e} rad')

    fig, (ax1, ax2) = plt.subplots(
        2, 1,
        sharex=True,
        figsize=(8, 5)
    )

    ax1.plot(t_rel, eys)
    ax1.set_ylabel('e_y [m]')
    ax1.grid(True)

    ax2.plot(t_rel, epsis)
    ax2.set_ylabel('e_psi [rad]')
    ax2.set_xlabel('time [s]')
    ax2.grid(True)

    fig.tight_layout()

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PATH, dpi=150)
    print(f'saved {OUT_PATH}')


if __name__ == '__main__':
    main()