# -*- coding: utf-8 -*-
"""读取传感器数据。P337/PDF349，代码行 1..10。"""

import os
import zipfile
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent / "data"
PUMP_FILE = Path(os.environ.get("CHAPTER8_PUMP_DATA", DATA / "pump_sensor.zip"))


def read_data(path=PUMP_FILE):
    path = Path(path)
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as archive, archive.open("pump_sensor.csv") as stream:
            data = pd.read_csv(stream)
    else:
        data = pd.read_csv(path)
    sensor_names = data.columns[data.columns.str.fullmatch(r"sensor_\d+")]
    if len(sensor_names) == 0 or not {"timestamp", "machine_status"} <= set(data.columns):
        raise ValueError("CSV 须包含 timestamp、machine_status 和 sensor_XX 列。")
    data["timestamp"] = pd.to_datetime(data["timestamp"], errors="raise")
    return data.sort_values("timestamp").reset_index(drop=True), sensor_names


if __name__ == "__main__":
    data, sensors = read_data()
    print(f"数据形状 {data.shape}，{len(sensors)} 个传感器列")
    print(data["machine_status"].value_counts().to_string())
