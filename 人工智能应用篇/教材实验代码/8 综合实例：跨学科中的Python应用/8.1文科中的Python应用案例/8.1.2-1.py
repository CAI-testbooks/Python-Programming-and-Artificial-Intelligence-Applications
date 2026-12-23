# -*- coding: utf-8 -*-
"""加载连边数据。P286–P287/PDF298–PDF299，代码行 1..12。"""

import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
EDGES = DATA / "facebook_combined.txt.gz"


def load_facebook(path=EDGES):
    facebook = pd.read_csv(
        path,
        compression="gzip",
        sep=r"\s+",
        names=["start_node", "end_node"],
    )
    return facebook


if __name__ == "__main__":
    facebook = load_facebook()
    print(facebook.head().to_string(index=False))
    print(len(facebook), "条边记录")
