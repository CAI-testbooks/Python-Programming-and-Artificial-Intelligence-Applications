# -*- coding: utf-8 -*-
"""获取天气数据。P298–P299/PDF310–PDF311，代码行 1..50。"""

from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
WEATHER_SOURCE = DATA / "weather_data_2023.xlsx"


def fetch_weather(output=WEATHER_SOURCE):
    import requests
    from bs4 import BeautifulSoup
    import pandas as pd

    # 存储所有月份的数据
    all_data_list = []

    # 遍历2023 年的每个月
    for month in range(1, 13):
        # 格式化月份为两位数
        month_str = f"{month:02d}"
        url = f"https://www.tianqi24.com/nanjing/history2023{month_str}.html"

        # 发送HTTP 请求并获取网页内容
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        response.encoding = "utf-8"  # 根据实际情况设置编码

        # 解析HTML 内容
        soup = BeautifulSoup(response.text, "html.parser")

        # 使用完整的CSS 选择器获取<ul> 元素
        weather_data = soup.select("#main > section > article:nth-child(2) > section > ul")

        # 检查是否找到了目标<ul> 元素
        if not weather_data:
            raise ValueError(f"{url} 未找到目标 <ul>，请检查网页结构。")

        # 遍历每个<li> 元素
        month_start = len(all_data_list)
        for li in weather_data[0].find_all("li"):
            # 提取各个字段
            fields = [div.text.strip() for div in li.find_all("div")]

            if len(fields) >= 6:  # 确保至少有6 个字段
                date = fields[0]  # 日期
                day_night = fields[1]  # 白天/ 晚上
                max_temp = fields[2]  # 高温
                min_temp = fields[3]  # 低温
                aqi = fields[4]  # AQI
                wind_direction = fields[5]  # 风向
                precipitation = fields[6] if len(fields) > 6 else "无"  # 降水量（如果存在）

                # 添加到数据列表
                all_data_list.append(
                    [date, day_night, max_temp, min_temp, aqi, wind_direction, precipitation]
                )

        if len(all_data_list) == month_start:
            raise ValueError(f"{url} 未找到有效天气记录。")

    # 创建DataFrame 并存储到Excel 文件
    df = pd.DataFrame(
        all_data_list, columns=["日期", "白天/晚上", "高温", "低温", "AQI", "风向", "降水量"]
    )
    if df.empty:
        raise ValueError("天气网页未提供可解析的记录。")
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(output, index=False)


if __name__ == "__main__":
    fetch_weather()
    print(f"数据已存入 {WEATHER_SOURCE}")
