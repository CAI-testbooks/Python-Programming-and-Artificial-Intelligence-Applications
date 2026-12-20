# -*- coding: utf-8 -*-
# 教材p261—264；使用Poliastro0.17与独立Python3.10环境；不替换轨道算法。
from astropy.time import Time
from matplotlib import pyplot as plt
from poliastro.bodies import Earth,Mars,Jupiter,Saturn, Sun
from poliastro.frames import Planes
from poliastro.plotting import StaticOrbitPlotter
from poliastro.twobody import Orbit

epoch = Time("2024-09-18 13:46:59", scale="tdb")
plotter = StaticOrbitPlotter(plane=Planes.EARTH_ECLIPTIC)
plotter.plot_body_orbit(Earth, epoch, label="Earth")
plotter.plot_body_orbit(Mars, epoch, label="Mars")
plotter.plot_body_orbit(Jupiter, epoch, label="Jupiter")
plotter.plot_body_orbit(Saturn, epoch, label="Saturn")
plt.show()
