# 第 8 章 综合实例：跨学科中的 Python 应用

目录按教材的大节排列。每个大节里的脚本按“小节号-本小节代码块序号”命名，例如 `8.1.2-1.py`。序号在每个小节从 1 开始。跨页的同一代码块保存在一个文件。5 个终端命令块默认打印命令，加 `--run` 才执行。文件与页码见《代码清单》，报错、修改方法与运行限制见《问题清单》。

## 运行环境

普通脚本用 Python 3.12 验证。解压后在章目录执行以下命令，再进入相应大节目录运行脚本。脚本通过自身位置查找数据，从其他工作目录启动也可以。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

运行下列深度学习案例时，按需在同一个虚拟环境安装对应软件包。Linux 或 macOS 终端使用 `.venv/bin/python`。安装 PyTorch 时，下列命令为 Windows 和 Linux 的 CPU 方案。

| 脚本 | 额外软件 |
| --- | --- |
| 8.2.1-4、8.2.1-5、8.2.1-6 气温 LSTM | `python -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu` |
| 8.1.3-2 壁画缺失检测 | 同一 CPU 索引安装 `torch==2.7.1 torchvision==0.22.1`，再用默认索引安装 `segmentation-models-pytorch==0.6.0` |
| 8.3.3-7、8.3.3-11 水泵 LSTM | `python -m pip install tensorflow==2.22.0`。Linux 验证使用同版本的 `tensorflow-cpu` |
| 8.2.2-4 仙人掌序列比对 | 安装 ClustalW 2.1 并将 `clustalw` 或 `clustalw2` 放入 PATH，或设置 `CLUSTALW_EXE` 为可执行文件的完整路径。已附本次生成的 ALN、DND，8.2.2-5、8.2.2-6 可直接读取 |
| 8.1.1-3、8.1.1-4、8.1.1-5 中文绘图 | 可用微软雅黑、黑体或 Noto CJK。也可设置 `CHAPTER8_CJK_FONT` 指定字体文件 |
| 8.3.1-5–8.3.1-19 压缩仿真 | 需有许可证的 Abaqus/CAE 和求解器。工程脚本按教材的 2022 版本语法编写 |

## 数据与启动顺序

每个大节的 `data/` 存放可运行示例需要读取的输入文件，例如诗词缓存、Facebook 边表、气温数据、序列文件和水泵数据包。目录内也有负责定位数据或加载其他编号脚本的辅助模块。请保留整个目录和相对位置。水泵数据的 ZIP 由脚本直接读取。

| 小节 | 数据与运行方式 |
| --- | --- |
| 8.1.1 诗词 | 附 370 首已清洗和去重的唐代文本。8.1.1-1 默认读取缓存，`--fetch` 可从教材网站重新抓取 100 页。8.1.1-2、8.1.1-3–8.1.1-5 可直接用缓存 |
| 8.1.2 Facebook | 已附教材所用压缩边表。各脚本可独立加载，最短路计算耗时高于其他步骤 |
| 8.1.3 敦煌壁画 | 在 `8.1文科中的Python应用案例/data/` 放入 `image_0167.jpg`、`original.jpg`、同一壁画的完整 U-Net 权重 `unet_mural.pth`。8.1.3-2 生成 `data/results/mask.png`。8.1.3-3 默认读 `before.jpg`，缺省时读 `original.jpg`，可在 `data/mask.png` 放入与原图匹配的人工掩码。也可用 `CHAPTER8_MURAL_DATA` 指定输入目录 |
| 8.2.1 气温 | 8.2.1-1 尝试抓取教材原站，验证时遇到 HTTP 503。可把原天气表 `weather_data_2023.xlsx` 放到 `8.2理科中的Python应用案例/data/`，再用 8.2.1-2 生成 `nanjing_weather2023.xlsx`。当处理后的教材数据不存在时，8.2.1-2–8.2.1-6 可使用已附的 Meteostat 南京站公开数据，运行时会打印来源 |
| 8.2.2 序列分析 | 已附 DAG1、CAPN3 及仙人掌数据。多记录 GenBank 由两条实际记录拼合。8.2.2-4 调用 ClustalW 重新生成比对文件，8.2.2-5 和 8.2.2-6 分别读取比对和引导树 |
| 8.2.3 二体与三体 | 无外部数据。8.2.3-6 和 8.2.3-11 分别求解并绘制轨迹 |
| 8.3.1 Abaqus | 在 `8.3工科中的Python应用案例/` 运行 `abaqus cae noGUI=8.3.1-15.py` 建模求解，再运行 `abaqus cae noGUI=8.3.1-19.py` 导出 `results/stress_strain.csv`，最后用普通 Python 运行 `8.3.1-20.py`。8.3.1-5–8.3.1-15、8.3.1-16–8.3.1-19 各自自动执行所在流程的前序步骤 |
| 8.3.2 栅格机器人 | 8.3.2-1–8.3.2-4 带固定种子的教学仿真地图。8.3.2-4 执行从路网规划到模拟跟踪的流程 |
| 8.3.3 水泵 | 已附教材原始压缩数据，可以直接读 ZIP 内的 CSV。8.3.3-10 查看训练、验证和测试集形状，8.3.3-11 默认训练 5 轮并输出模型、图和指标。已有相同结构模型时可用 `--predict-only`，配合 `--model` 指定路径 |

## 数据来源

- 唐代文本取自教材选用的古诗词网诗词列表。第一百页后未继续抓取。列表收录多朝代，抓取脚本筛选网页标为唐代的条目。[古诗词网](https://m.gushici.net/shici/index.html)
- Facebook 网络为 Stanford SNAP 的无向匿名网络。[数据说明](https://snap.stanford.edu/data/ego-Facebook.html)
- 替代气温取站点 58238 的 2023 年日均温列。[站点日数据](https://bulk.meteostat.net/v2/daily/58238.csv.gz) · [站点元数据](https://bulk.meteostat.net/v2/stations/full.json.gz)
- DAG1 为 GRCh38 的 NC_000003.12 区间 49468948–49535615，CAPN3 为 NC_000015.10 区间 42359510–42412326。[DAG1 记录](https://www.ncbi.nlm.nih.gov/nuccore/NC_000003.12?from=49468948&to=49535615) · [CAPN3 记录](https://www.ncbi.nlm.nih.gov/nuccore/NC_000015.10?from=42359510&to=42412326)
- 仙人掌多序列数据为 Biopython 样例。[opuntia.fasta](https://raw.githubusercontent.com/biopython/biopython/master/Doc/examples/opuntia.fasta)
- 水泵为教材给出的原始链接。ZIP 内的 `pump_sensor.csv` 直接用于验证。[pump_sensor.zip](https://ga-data-cases.s3.eu-central-1.amazonaws.com/pump_sensor.zip)
- Abaqus 命令用法及端面查找参数参照版本文档。[abqpy 2022 CLI](https://hailin.wang/abqpy/en/2022/cli.html) · [FaceArray.findAt](https://abqpy.readthedocs.io/projects/pyabaqus/en/stable/reference/mdb/model/part_assembly/geometry.html)


---

# 第8章 综合实例：跨学科中的Python应用

本目录为《Python编程与人工智能应用：人工智能应用篇》第8章配套代码。

## 教材位置与代码索引

按教材章节与小标题整理。页码为所提供一校 PDF 的文件页序（从第 1 页起），便于直接定位；不同版本页码可能变化。

| 教材位置 / 小标题 | PDF 页序 | 代码 |
| --- | --- | --- |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.1-1.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.1-1.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.1-2.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.1-2.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.1-3.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.1-3.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.1-4.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.1-4.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.1-5.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.1-5.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.2-1.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.2-1.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.2-2.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.2-2.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.2-3.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.2-3.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.2-4.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.2-4.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.2-5.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.2-5.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.2-6.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.2-6.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.2-7.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.2-7.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.2-8.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.2-8.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.2-9.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.2-9.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.3-1.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.3-1.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.3-2.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.3-2.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/8.1.3-3.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.1.3-3.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/data/__init__.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/__init__.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/data/_blocks.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/_blocks.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/data/chapter_paths.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/chapter_paths.py) |
| 8.1 文科中的Python应用案例 | 291 | [8.1文科中的Python应用案例/data/mural_paths.py](8.1%E6%96%87%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/mural_paths.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.1-1.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.1-1.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.1-2.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.1-2.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.1-3.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.1-3.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.1-4.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.1-4.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.1-5.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.1-5.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.1-6.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.1-6.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.2-1.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.2-1.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.2-2.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.2-2.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.2-3.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.2-3.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.2-4.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.2-4.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.2-5.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.2-5.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.2-6.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.2-6.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-1.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-1.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-10.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-10.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-11.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-11.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-2.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-2.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-3.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-3.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-4.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-4.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-5.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-5.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-6.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-6.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-7.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-7.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-8.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-8.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/8.2.3-9.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.2.3-9.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/data/__init__.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/__init__.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/data/_blocks.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/_blocks.py) |
| 8.2 理科中的Python应用案例 | 309 | [8.2理科中的Python应用案例/data/sequence_paths.py](8.2%E7%90%86%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/sequence_paths.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-1.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-1.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-10.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-10.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-11.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-11.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-12.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-12.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-13.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-13.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-14.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-14.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-15.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-15.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-16.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-16.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-17.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-17.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-18.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-18.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-19.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-19.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-2.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-2.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-20.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-20.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-3.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-3.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-4.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-4.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-5.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-5.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-6.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-6.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-7.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-7.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-8.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-8.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.1-9.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.1-9.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.2-1.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.2-1.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.2-2.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.2-2.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.2-3.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.2-3.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.2-4.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.2-4.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-1.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-1.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-10.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-10.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-11.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-11.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-2.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-2.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-3.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-3.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-4.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-4.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-5.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-5.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-6.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-6.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-7.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-7.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-8.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-8.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/8.3.3-9.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/8.3.3-9.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/data/__init__.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/__init__.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/data/_blocks.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/_blocks.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/data/abaqus_stages.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/abaqus_stages.py) |
| 8.3 工科中的Python应用案例 | 331 | [8.3工科中的Python应用案例/data/robot_demo.py](8.3%E5%B7%A5%E7%A7%91%E4%B8%AD%E7%9A%84Python%E5%BA%94%E7%94%A8%E6%A1%88%E4%BE%8B/data/robot_demo.py) |

## 使用说明

运行前请按教材安装依赖；涉及数据文件、图像、模型及数据库的示例，请保留其相对路径，并按代码中的配置准备运行环境。

[返回分册主页](../../README.md)
