'''
Author: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
Date: 2025-12-12 20:41:10
LastEditors: linlinlin123456 37059062+linlinlin123456@users.noreply.github.com
LastEditTime: 2025-12-13 12:03:32
FilePath: /NLP_exercise/day01/total_sum.py
Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
'''
from iteratools import chain       
def total_sum(*args):
    return sum(chain.from_iterable(args))