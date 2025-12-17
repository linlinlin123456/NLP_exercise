'''
Author: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
Date: 2025-12-13 15:55:14
LastEditors: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
LastEditTime: 2025-12-16 22:57:25
FilePath: /NLP_exercise/day03/RNN_exercise.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
import torch.nn as nn
import torch

def rnn_demo():
    my_rnn = nn.RNN(
        input_size=5,
        hidden_size=6,
        num_layers=1,
        nonlinearity='tanh',
        batch_first=True,
        bidirectional=False
    )
    # the first parameter is the sentence length
    # the second parameter is the batch size
    # the third parameter is the feature dimension
    input = torch.randn(1,3,5)
    # the first parameter is the number of layers * number of directions
    # the second parameter is the batch size
    # the third parameter is hidden_size
    h0 = torch.randn(1,3,6)
    output, hn = my_rnn(input, h0)
    print("Output shape:", output.shape)
    
