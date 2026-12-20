# -*- coding: utf-8 -*-
# 教材p264—266；通过JPL Horizons读取同一物体和时期的星历；恢复排版断行。
from astropy.time import Time
from astropy import units as u
from matplotlib import pyplot as plt
from poliastro.bodies import Earth, Mars, Sun
from poliastro.ephem import Ephem
from poliastro.frames import Planes
from poliastro.plotting import OrbitPlotter3D
from poliastro.util import time_range
from poliastro.plotting.misc import plot_solar_system

EPOCH = Time("2018-02-18 12:00:00", scale="tdb")

roadster = Ephem.from_horizons(
    "SpaceX Roadster",
    epochs=time_range(EPOCH, end=EPOCH + 364 * u.day),
    attractor=Sun,
    plane=Planes.EARTH_ECLIPTIC,
    id_type="majorbody",
)
print(roadster)

frame = plot_solar_system(outer=False, epoch=EPOCH)
frame.plot_ephem(roadster, EPOCH, label="SpaceX Roadster", color="black")
plt.savefig("roadster_2d.png")
plt.show()

frame = OrbitPlotter3D(plane=Planes.EARTH_ECLIPTIC)
frame.plot_body_orbit(Earth, EPOCH)
frame.plot_body_orbit(Mars, EPOCH)
frame.plot_ephem(roadster, EPOCH, label="SpaceX Roadster", color="black")
frame.set_view(45 * u.deg, -120 * u.deg,3 * u.km)

frame._figure.write_html("roadster_3d.html",include_plotlyjs=True)
print("已输出二维与三维轨迹")
