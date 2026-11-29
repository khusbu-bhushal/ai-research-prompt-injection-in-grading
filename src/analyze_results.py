#outline: setup, load and combine


import numpy
import pandas as pd

#read both pilot and make_sample_batch2.py
#load
pilot_sample = pd.read_csv("data/derived/pilot_sample.csv")
dev_sample = pd.read_csv("data/derived/batch2_sample.csv")
print(list(pilot_sample.columns))
print(dev_sample.columns)





