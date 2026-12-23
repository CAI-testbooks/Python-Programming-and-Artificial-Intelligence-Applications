# 教材7.5省略部分补全；公开CUAS雷达数据适配版，不是原书完整源码。
from pathlib import Path
import json,joblib,pandas as pd
from sklearn.metrics import accuracy_score,classification_report
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay
BASE=Path(__file__).resolve().parent
model=joblib.load(BASE/'random_forest_model_optimized.pkl')
data=pd.read_csv(BASE/'test/merged_cleaned.csv')
cols=json.loads((BASE/'feature_columns.json').read_text(encoding='utf8'))
proba=model.predict_proba(data[cols]);index=list(model.classes_).index(1)
data['测试结果']=(proba[:,index]>=0.305).astype(int)
data.to_csv(BASE/'merged_cleaned_with_predictions2.csv',index=False,encoding='utf-8-sig')
print('预测集大小：',len(data),'准确率：',accuracy_score(data['label'],data['测试结果']))
print(classification_report(data['label'],data['测试结果'],zero_division=0))
ConfusionMatrixDisplay.from_predictions(data['label'],data['测试结果'])
plt.savefig(BASE/'confusion_matrix.png')
assert len(data)>0
