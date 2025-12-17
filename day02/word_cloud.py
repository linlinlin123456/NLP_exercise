'''
Author: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
Date: 2025-12-13 12:03:46
LastEditors: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
LastEditTime: 2025-12-13 12:28:37
FilePath: /NLP_exercise/day01/word_cloud.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import jieba.posseg as pseg
from wordcloud import WordCloud
import pandas as pd
import matplotlib.pyplot as plt
from itertools import chain
def get_a_list(text):
    words = pseg.lcut(text)
    a_list = [word.word for word in words if word.flag.startswith('a')]
    return a_list

def dm_word_cloud():

    # 读取数据
    train_data = pd.read_csv('data.xlsx', sep='\t')
    #获取正样本数据
    p_train_data = train_data[train_data['label']==1]['sentence']
    
    # 获取正样本中形容词
    p_a_train_vocab = list(chain(*map(lambda x:get_a_list(x), p_train_data)))

    get_word_cloud(p_train_data)

def get_word_cloud(key_word_list):
    wordcloud = WordCloud(font_path='simhei.ttf', width=800, height=400, background_color='white').generate(' '.join(key_word_list))
    str = ''.join(key_word_list)
    wordcloud.generate(str)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.show()

