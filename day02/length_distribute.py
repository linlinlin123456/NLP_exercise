'''
Author: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
Date: 2025-12-12 19:36:17
LastEditors: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
LastEditTime: 2025-12-13 13:30:10
FilePath: /NLP_exercise/day01/length_distribute.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def distribute_lengths():
    # 读取数据
    df = pd.read_csv('data.xlsx', sep='\t')
    
    df['text_length'] = map(lambda x:len(x), df['text'])
    print(df['text_length'].head())
    #画图
    sns.countplot(x='text_length', data=df)
    plt.title('Text Length Distribution')
    plt.show()

distribute_lengths()

def dm_stripplot():
    # 读取数据
    df = pd.read_csv('data.xlsx', sep='\t')
    
    df['text_length'] = map(lambda x:len(x), df['text'])
    print(df['text_length'].head())
    #画图
    sns.stripplot(x='label', y='text_length', data=df)
    plt.title('Text Length Distribution by Label')
    plt.show()