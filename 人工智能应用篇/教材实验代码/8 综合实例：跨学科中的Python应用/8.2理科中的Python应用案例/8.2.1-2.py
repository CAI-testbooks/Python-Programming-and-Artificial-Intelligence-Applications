# -*- coding: utf-8 -*-
"""计算平均气温。P300/PDF312，代码行 1..10。"""

from data._blocks import load_block

_block_8_2_1_1 = load_block("8.2.1-1")
DATA = _block_8_2_1_1.DATA
WEATHER_SOURCE = _block_8_2_1_1.WEATHER_SOURCE

import pandas as pd

WEATHER_DAILY = DATA / "nanjing_weather2023.xlsx"
STATION_DATA = DATA / "meteostat_58238_2023.csv"


def calculate_daily(source=WEATHER_SOURCE, output=WEATHER_DAILY):
    df = pd.read_excel(source)
    df.columns = [str(col).strip() for col in df.columns]
    dates = df["日期"].astype(str).str.strip()
    dates = dates.where(dates.str.match(r"^2023-"), dates + "-2023")
    iso_dates = dates.str.match(r"^2023-")
    df["日期"] = pd.to_datetime(dates.where(iso_dates), format="%Y-%m-%d").fillna(
        pd.to_datetime(dates.where(~iso_dates), format="%m-%d-%Y")
    )
    for col in ("高温", "低温"):
        df[col] = pd.to_numeric(df[col].astype(str).str.extract(r"([-+]?\d+(?:\.\d+)?)")[0])
    if df[["日期", "高温", "低温"]].isna().any().any():
        raise ValueError("天气表含无效日期或缺少高温、低温。")
    df["平均气温"] = (df["高温"] + df["低温"]) / 2
    daily = df.groupby("日期", as_index=False)["平均气温"].mean()
    daily.to_excel(output, index=False)
    return daily


def load_daily():
    if WEATHER_DAILY.is_file():
        data = pd.read_excel(WEATHER_DAILY)
        data.columns = [str(col).strip() for col in data.columns]
        dates = data["日期"].astype(str)
        short_dates = dates.str.fullmatch(r"\d{1,2}-\d{1,2}")
        data["日期"] = pd.to_datetime(dates.where(~short_dates, "2023-" + dates), format="mixed")
        source = WEATHER_DAILY.name
    else:
        data = pd.read_csv(STATION_DATA, parse_dates=["日期"])
        source = "Meteostat 南京站 58238（替代数据）"
    data = data.sort_values("日期").reset_index(drop=True)
    print(f"气温数据来源：{source}")
    return data


if __name__ == "__main__":
    if WEATHER_SOURCE.is_file():
        daily = calculate_daily()
        print(f"{len(daily)} 条日温度记录写入 {WEATHER_DAILY}")
    else:
        station_output = DATA / "nanjing_weather2023_meteostat.xlsx"
        daily = load_daily()
        daily.to_excel(station_output, index=False)
        print(f"{len(daily)} 条记录写入 {station_output}")
