# 教材7.5省略部分补全；公开CUAS雷达数据适配版，不是原书完整源码。
import pandas as pd
import numpy as np
from pathlib import Path
BASE=Path(__file__).resolve().parent
FILES={'train':('radar_train_source.xlsx','tracks_2019-10-11T141819-R2.xlsx'),
       'test':('radar_test_source.xlsx','tracks_2019-10-11T154331-R1.xlsx')}

def process_and_save_to_csv(input_file_path,middle_path,output_file_path,split='train'):
    """教材省略部分的补全：公开雷达数据适配、按航迹分组与清洗。"""
    df=pd.read_excel(input_file_path)
    labels=pd.read_csv(BASE/'track_labels.csv')
    labels=labels[(labels['folder']=='Demo-0')&(labels['file']==FILES[split][1])]
    labels=labels[labels['label'].isin(['UAV','BIRD'])]
    mapping=labels.set_index('system_track_id')['label'].map({'UAV':1,'BIRD':0})
    df['label']=df['SystemTrackID'].map(mapping)
    df=df.dropna(subset=['label','SystemTrackID'])
    df['航迹ID']=split+'_'+df['SystemTrackID'].astype(int).astype(str)
    df=df.rename(columns={'azimuth':'目标方位角','range':'目标斜距','rcs':'RCS'})
    # 原始数据没有采样时间戳，不虚构测量时间；直接使用雷达测得的速度。
    df['相对高度']=df['目标斜距']*np.sin(np.deg2rad(df['elevation']))
    pos=df[['posX','posY','posZ']].to_numpy(dtype=float)
    vel=df[['veloX','veloY','veloZ']].to_numpy(dtype=float)
    df['径向速率']=np.sum(pos*vel,axis=1)/np.maximum(np.linalg.norm(pos,axis=1),1e-9)
    df['速度']=np.linalg.norm(vel,axis=1)
    df.to_csv(middle_path,index=False)
    numeric=['目标方位角','目标斜距','相对高度','RCS','径向速率','速度']
    df[numeric]=df[numeric].replace([np.inf,-np.inf],np.nan)
    for column in numeric:df[column]=df.groupby('航迹ID')[column].transform(lambda s:s.fillna(s.median()))
    df=df.dropna(subset=numeric)
    counts=df.groupby('航迹ID')['航迹ID'].transform('size')
    df=df[counts>=5]
    df['label']=df['label'].astype(int)
    df.to_csv(output_file_path,index=False)
    print(split,'实际点数',len(df),'航迹数',df['航迹ID'].nunique())
    return df

def process_speed_and_write(input_file_path,output_file_path):
    df=pd.read_csv(input_file_path)
    # 直接保留公开数据内测得的速度，避免用未知时间间隔求导。
    df.to_csv(output_file_path,index=False)
    return df
