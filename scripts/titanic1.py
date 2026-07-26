# Importing Required Libraries
import pandas as pd
import numpy as np
import matplotlib.pylab as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import sklearn.metrics

#Load the dataset
train_df = pd.read_csv("/kaggle/input/titanic/train.csv")
print(train_df.shape)
train_df.head()
