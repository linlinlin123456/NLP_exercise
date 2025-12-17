'''
Author: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
Date: 2025-12-12 15:05:37
LastEditors: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
LastEditTime: 2025-12-12 15:53:49
FilePath: /NLP_exercise/day01/fasttext.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import fasttext
model = fasttext.train_unsupervised('wiki_en_ready.txt')
model.save_model("wiki_en_fasttext.bin")
print(model.words[:10])  # 输出前10个词
print(model.get_word_vector("example"))  # 获取单词"example"的词向量表示
print(model.get_nearest_neighbors("example"))  # 获取与"example"最相似的词