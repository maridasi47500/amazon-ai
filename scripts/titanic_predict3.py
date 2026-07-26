#Split into training and testing sets

predictors = data_clean[['Age','Fare','Pclass','SibSp','Parch']]

targets = data_clean.Survived

pred_train, pred_test, tar_train, tar_test  =   train_test_split(predictors, targets, test_size=.3)

print(pred_train.shape) # (623, 5)
print(pred_test.shape) # (268, 5)
print(tar_train.shape) # (623,)
print(tar_test.shape) # (268,)
#Build model on training data
###############################################
classifier=RandomForestClassifier()
classifier=classifier.fit(pred_train,tar_train)

predictions=classifier.predict(pred_test)

print(sklearn.metrics.confusion_matrix(tar_test,predictions))
print(sklearn.metrics.accuracy_score(tar_test, predictions))

feat_importances = pd.Series(classifier.feature_importances_, index=pred_train.columns)
feat_importances.sort_values().plot(kind='barh')
