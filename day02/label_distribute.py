'''
Author: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
Date: 2025-12-12 19:07:13
LastEditors: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
LastEditTime: 2025-12-12 19:12:59
FilePath: /NLP_exercise/day01/label_distribute.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
def distribute_labels():
    # 读取数据
    df = pd.read_csv('data.xlsx',sep='\t')
    sns.countplot(x='label', data=df)
    plt.title('Label Distribution')
    plt.show()
distribute_labels()