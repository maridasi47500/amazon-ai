# Data Cleaning

#Drop Unwanted Colums
train_df.drop(['PassengerId','Name','Ticket'],axis=1,inplace=True)

# Checking Missing Values
train_df.isnull().sum()

# Missing Value Treatment
age_median = train_df['Age'].median()
train_df["Age"].fillna(age_median,inplace=True)

cabin_fill = "-"
train_df['Cabin'].fillna(cabin_fill,inplace=True)

emb_mode = train_df['Embarked'].mode()[0]
train_df['Embarked'].fillna(emb_mode,inplace=True)

data_clean = train_df

# Basic Stats
train_df.describe()
