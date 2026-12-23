# -*- coding: utf-8 -*-
# 教材p261—264；使用Poliastro0.17与独立Python3.10环境；不替换轨道算法。
from astropy.time import Time
from matplotlib import pyplot as plt
from poliastro.bodies import Earth,Mars,Jupiter,Saturn, Sun
from poliastro.frames import Planes
from poliastro.plotting import StaticOrbitPlotter
from poliastro.twobody import Orbit

epoch = Time("2024-09-19 21:45:50", scale="tdb")
plotter = StaticOrbitPlotter()

earth_plots_t, earth_plots_p = plotter.plot_body_orbit(Earth, epoch, label="Earth")
earth_plots_t[0].set_linestyle("-")   # 实线
earth_plots_t[0].set_linewidth(0.5)
earth_plots_p.set_marker("H")         # 六边形
earth_plots_p.set_markersize(10)

mars_plots_t, mars_plots_p = plotter.plot_body_orbit(Mars, epoch, label="Mars")
mars_plots_t[0].set_dashes([0, 1, 0, 1, 1, 0])
mars_plots_t[0].set_linewidth(2)
mars_plots_p.set_marker("D")          # 菱形
mars_plots_p.set_markersize(10)
mars_plots_p.set_fillstyle("none")
mars_plots_p.set_markeredgewidth(1)

jupiter_plots_t, jupiter_plots_p = plotter.plot_body_orbit(Jupiter, epoch, label="Jupiter")
jupiter_plots_t[0].set_linestyle("")  # 无线
jupiter_plots_p.set_marker("*")       # 星形
jupiter_plots_p.set_markersize(15)

plt.savefig("custom_orbits.png")
plt.show()
