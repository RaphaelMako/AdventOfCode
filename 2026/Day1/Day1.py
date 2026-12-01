"""
It begins again! 
Part A) Find the three most common numbers in the input and multiply them together.
"""

import pandas as pd
import math

values = pd.read_csv('./day1.txt', header=None)

counts = values[0].value_counts()

top_3 = counts.head(3).index.to_list()

multiplied_top_3 = math.prod(top_3)

print("Top 3: ", multiplied_top_3)
# 369234600

"""
Part B) Now we need to find the three least common numbers in the input and multiply them together.
"""

bot_3 = counts.tail(3).index.to_list()

multiplied_bot_3 = math.prod(bot_3)

print("Bottom 3: ", multiplied_bot_3)