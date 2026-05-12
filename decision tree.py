from sklearn.metrics import accuracy_score,classification_report,confusion_matrix
from sklearn.tree import DecisionTreeClassifier,plot_tree
from sklearn.model_selection import train_test_split
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from Naive_Bayes import y_pred

df = pd.read_csv("diabetes.csv")

x = df.drop('Outcome',axis=True)
y = df["Outcome"]

x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

model = DecisionTreeClassifier(max_depth=3)
model.fit(x_train,y_train)

y_pred = model.predict(x_test)

print("Accuracy",accuracy_score(y_test,y_pred))
print("classificcation report",classification_report(y_test,y_pred))

cm = confusion_matrix(y_test,y_pred)
sns.heatmap(cm,annot=True,fmt='d')

plt.show()

plt.figure(figsize=(12,6))
plot_tree(model,feature_names=x.columns,class_names=['No','Yes'],filled=True)
plt.show()


