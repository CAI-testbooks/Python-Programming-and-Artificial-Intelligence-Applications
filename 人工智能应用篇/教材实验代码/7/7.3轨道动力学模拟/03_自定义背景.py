# -*- coding: utf-8 -*-
# 教材p261—264；使用Poliastro0.17与独立Python3.10环境；不替换轨道算法。
from astropy.time import Time
from matplotlib import pyplot as plt
from poliastro.bodies import Earth,Mars,Jupiter,Saturn, Sun
from poliastro.frames import Planes
from poliastro.plotting import StaticOrbitPlotter
from poliastro.twobody import Orbit

epoch = Time("2024-09-20 18:39:45", scale="tdb")
fig, ax = plt.subplots()

ax.grid(True)
ax.set_title("Earth, Mars,Jupiter and Saturn")
ax.set_facecolor("Gray")

plotter = StaticOrbitPlotter(ax)
plotter.plot_body_orbit(Earth, epoch, label="Earth")
plotter.plot_body_orbit(Mars, epoch, label="Mars")
plotter.plot_body_orbit(Jupiter, epoch, label="Jupiter")
plotter.plot_body_orbit(Saturn, epoch, label="Saturn")
plt.show()
