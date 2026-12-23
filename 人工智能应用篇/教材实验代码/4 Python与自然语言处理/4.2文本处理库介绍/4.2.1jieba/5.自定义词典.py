import jieba  # 导入jieba库
jieba.load_userdict("自定义词典.txt")  # 导入自定义词典
seg_list = jieba.cut('我来到吉林省长春市高新技术产业开发区光谷大街1188号', cut_all=False)  # 当cut_all为true时代表使用的为全模式
print("Result: " + "/ ".join(seg_list))  # 使用"/"区分每个单词

# 结果：“Result: 我/ 来到/ 吉林省/ 长春市/ 高新技术产业/ 开发区/ 光谷大街/ 1188号”