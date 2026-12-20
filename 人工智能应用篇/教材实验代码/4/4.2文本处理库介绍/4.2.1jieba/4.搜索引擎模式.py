import jieba  # 导入jieba库
seg_list = jieba.cut_for_search("我来到吉林省长春市高新技术产业开发区光谷大街1188号")  # cut_for_search为搜索引擎模式函数
print("Result: " + "/ ".join(seg_list))  # 使用"/"区分每个单词

# 结果：“Result: 我/ 来到/ 吉林/ 吉林省/ 长春/ 长春市/ 高新/ 技术/ 高新技术/ 产业/ 开发/ 开发区/ 光谷/ 大街/ 1188/ 号”