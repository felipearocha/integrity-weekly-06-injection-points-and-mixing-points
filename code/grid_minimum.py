"""Remaining life at an injection point: one spot reading against a UT grid.

Follows API 570, 4th Edition (2016): 5.10 prefers radiography, UT scanning or a
closely spaced UT grid at injection points to establish the minimum measured
thickness at each CML; 7.1.2 long term corrosion rate; 7.2 remaining life.

Units: mm, mm/yr, years. The grid is 4 clock positions by 8 stations, 50 mm
apart, starting at the injection nozzle.
Limits: the rate uses nominal wall as the initial thickness, which is only
acceptable when no baseline reading exists. All readings are synthetic.
"""
import numpy as np

CLOCK = ["12 o'clock", "3 o'clock", "6 o'clock", "9 o'clock"]
STEP_MM = 50   # spacing of the stations along the pipe
grid = np.array([
    [9.0, 9.1, 9.0, 8.9, 9.0, 9.1, 9.0, 9.0],
    [9.0, 8.9, 8.8, 8.6, 8.7, 8.9, 9.0, 9.0],
    [8.9, 8.6, 7.4, 6.1, 6.6, 7.8, 8.7, 8.9],
    [9.0, 8.9, 8.7, 8.5, 8.8, 8.9, 9.0, 9.1],
])  # mm, rows follow CLOCK, columns run downstream
T_NOMINAL_MM, T_REQUIRED_MM = 9.3, 4.2
YEARS_IN_SERVICE = 6.0


def rate_and_life(t_mm):
    rate = (T_NOMINAL_MM - t_mm) / YEARS_IN_SERVICE   # mm/yr
    return rate, (t_mm - T_REQUIRED_MM) / rate        # years


spot = grid[0, 0]   # CML on file: top of pipe, at the nozzle
for label, t_mm in (("spot", spot), ("grid min", grid.min())):
    rate, life = rate_and_life(t_mm)
    print(f"{label}: {t_mm:.1f} mm,",
          f"{rate:.2f} mm/yr, {life:.1f} yr")
row, col = np.unravel_index(grid.argmin(), grid.shape)
print(f"thinnest: {CLOCK[row]}, {col * STEP_MM} mm past nozzle")
print(f"under 7.0 mm: {(grid < 7.0).sum()} of {grid.size}")
assert grid.shape == (4, 8) and grid.min() == 6.1 and spot == 9.0
assert abs(rate_and_life(9.0)[0] - 0.05) < 1e-9 and abs(rate_and_life(9.0)[1] - 96.0) < 1e-6
assert abs(rate_and_life(6.1)[0] - 3.2 / 6.0) < 1e-9
assert abs(rate_and_life(6.1)[1] - 1.9 / (3.2 / 6.0)) < 1e-9   # 3.56 years
assert (row, col) == (2, 3) and (grid < 7.0).sum() == 2
