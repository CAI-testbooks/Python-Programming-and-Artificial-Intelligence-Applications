# 教材7.5省略部分补全；公开CUAS雷达数据适配版，不是原书完整源码。
import pandas as pd

def _features(input_file,output_file,columns):
    df=pd.read_csv(input_file)
    agg={column:['mean','std','min','max'] for column in columns}
    out=df.groupby('航迹ID').agg(agg).fillna(0)
    out.columns=['_'.join(c) for c in out.columns]
    out['label']=df.groupby('航迹ID')['label'].first()
    out.reset_index().to_csv(output_file,index=False)

def feature1Ca(i,o):_features(i,o,['速度'])
def feature2Ca(i,o):_features(i,o,['RCS','径向速率'])
def feature3Ca(i,o):_features(i,o,['目标方位角','目标斜距','相对高度'])

def merge_csvs(file1,file2,output_file):
    df1=pd.read_csv(file1);df2=pd.read_csv(file2)
    if not df1['航迹ID'].is_unique or not df2['航迹ID'].is_unique:raise ValueError('航迹ID必须唯一')
    shared=(set(df1)&set(df2))-{'航迹ID'}
    check=df1.merge(df2,on='航迹ID',suffixes=('_left','_right'))
    for c in shared:
        if not check[c+'_left'].equals(check[c+'_right']):raise ValueError('共同字段不一致：'+c)
    merged=pd.merge(df1,df2.drop(columns=list(shared)),on='航迹ID',how='inner',validate='one_to_one')
    merged.to_csv(output_file,index=False)
