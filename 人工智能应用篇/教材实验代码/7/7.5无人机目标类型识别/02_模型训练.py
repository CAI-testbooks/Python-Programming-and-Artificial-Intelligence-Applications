# 教材7.5省略部分补全；公开CUAS雷达数据适配版，不是原书完整源码。
import os,json
from pathlib import Path
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold,cross_val_score
from sklearn.metrics import accuracy_score,classification_report
from bayes_opt import BayesianOptimization
import joblib
BASE=Path(__file__).resolve().parent
train_data=pd.read_csv(BASE/'train/merged_cleaned.csv')
test_data=pd.read_csv(BASE/'test/merged_cleaned.csv')
columns=[c for c in train_data.columns if c not in ['航迹ID','label']]
features_train=train_data[columns];labels_train=train_data['label']
features_test=test_data[columns];labels_test=test_data['label']
assert set(train_data['航迹ID']).isdisjoint(test_data['航迹ID'])
cv=StratifiedKFold(n_splits=min(5,int(labels_train.value_counts().min())),shuffle=True,random_state=42)

def rf_cv(n_estimators,max_depth,min_samples_split,min_samples_leaf):
    estimator=RandomForestClassifier(n_estimators=int(n_estimators),max_depth=int(max_depth),
        min_samples_split=int(min_samples_split),min_samples_leaf=int(min_samples_leaf),random_state=42,n_jobs=-1)
    return cross_val_score(estimator,features_train,labels_train,cv=cv,scoring='accuracy').mean()
rf_bo=BayesianOptimization(rf_cv,{'n_estimators':(10,500),'max_depth':(1,200),
    'min_samples_split':(2,20),'min_samples_leaf':(1,20)},random_state=42)
quick=os.environ.get('BOOK_QUICK_TEST','0')=='1'
init_points,n_iter=(2,3) if quick else (50,950)
print('真实贝叶斯优化轮数：',init_points,n_iter,'快速测试：',quick,flush=True)
rf_bo.maximize(init_points=init_points,n_iter=n_iter)
best={k:int(v) for k,v in rf_bo.max['params'].items()}
model=RandomForestClassifier(**best,random_state=42,n_jobs=-1)
model.fit(features_train,labels_train)
joblib.dump(model,BASE/'random_forest_model_optimized.pkl')
(BASE/'feature_columns.json').write_text(json.dumps(columns,ensure_ascii=False),encoding='utf8')
pred=model.predict(features_test)
print('训练标签计数：',labels_train.value_counts().to_dict())
print('测试标签计数：',labels_test.value_counts().to_dict())
print('独立测试准确率：',accuracy_score(labels_test,pred))
print(classification_report(labels_test,pred,zero_division=0))
assert len(pred)==len(test_data)
