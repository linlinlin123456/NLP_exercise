import torch
import tensorflow as tf
from tensorflow.keras.preprocessing import text
from torch.utils.tensorboard import SummaryWriter   
import jieba
import torch.nn as nn
import tensorboard as tb

#wordembedding
def word_embedding_show():
    sentence1 = ["I love natural language processing",
                 "Word embeddings are fun to work with",
                 "Deep learning models can learn word representations"]
    sentence2 = ["I adore studying NLP",
                 "Working with word embeddings is enjoyable",
                 "Neural networks can capture semantic meanings of words"]
    sentences = sentence1 + sentence2
    word_list = []
    # 进行分词
    for i in sentences:
        word_list.append(jieba.lcut(i)) 
    print(word_list,'word_list')
    # 使用Keras的Tokenizer进行词嵌入
    myTokenizer = text.Tokenizer()
    myTokenizer.fit_on_texts(word_list)
    print(myTokenizer.word_index,'word_index')
    my_token_list = myTokenizer.index_word.values()
    print(my_token_list,'my_token_list')
    sequences = myTokenizer.texts_to_sequences(word_list)
    print(sequences,'sequences')
    #创建embedding层
    embd = nn.Embedding(num_embeddings=len(my_token_list), embedding_dim=8)  # 词汇表大小+1，嵌入维度为8
    #可视化展示
    writer = SummaryWriter()
    writer.add_embedding(embd.weight.data, my_token_list)
    writer.close()

    #取出每个词的向量表示
    for i  in range(len(my_token_list)):
        word_vector = embd(torch.tensor(i))
        print(f"Word: {myTokenizer.index_word[i+1]}, Vector: {word_vector.detach().numpy()}")
word_embedding_show()