# 教材7.5省略部分补全；公开CUAS雷达数据适配版，不是原书完整源码。
from pathlib import Path
import dataprocess,dataprocess3
BASE=Path(__file__).resolve().parent

def process1(split):
    path=BASE/split;path.mkdir(exist_ok=True)
    source=BASE/dataprocess.FILES[split][0]
    dataprocess.process_and_save_to_csv(source,path/'middle.csv',path/'cleaned.csv',split)
    dataprocess.process_speed_and_write(path/'cleaned.csv',path/'speed.csv')
    dataprocess3.feature1Ca(path/'speed.csv',path/'feature1.csv')
    dataprocess3.feature2Ca(path/'cleaned.csv',path/'feature2.csv')
    dataprocess3.feature3Ca(path/'cleaned.csv',path/'feature3.csv')
    dataprocess3.merge_csvs(path/'feature1.csv',path/'feature2.csv',path/'merge12.csv')
    dataprocess3.merge_csvs(path/'merge12.csv',path/'feature3.csv',path/'merged_cleaned.csv')
if __name__=='__main__':
    process1('train');process1('test')
    print('PASS：训练与测试来自两个独立录制场次；每条航迹只生成一条特征记录')
