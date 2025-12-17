'''
Author: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
Date: 2025-12-09 15:22:41
LastEditors: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
LastEditTime: 2025-12-12 15:05:43
FilePath: /NLP_exercise/day01/jieba.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import  jieba
content="我来到澳洲悉尼新南威尔士大学"
result=jieba.cut(content,cut_all=True)
print("Full Mode: " + "/ ".join(result))  # 全模式
print(list(jieba.cut(content)))  # 精确模式
print("/ ".join(jieba.cut_for_search(content)))  # 搜索引擎

import torch

a = torch.randn(2,3,4)
print(a)
b=[1,2,3,4,5,6]
print(b[:4])

