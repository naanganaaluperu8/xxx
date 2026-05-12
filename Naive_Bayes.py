from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score,classification_report
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

from Linear_with_package import model, y_pred

data = load_iris(as_frame=True)
df = data.frame

print(df.head())

x = df.drop('target',axis = 1)
y = df['target']

x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

model = GaussianNB()
model.fit(x_train,y_train)

y_pred = model.predict(x_test)

print("Accuracy Score:",accuracy_score(y_test,y_pred))
print(classification_report(y_test,y_pred,target_names=data.target_names))

df['species'] = df['target'].map({
    0: data.target_names[0],
    1: data.target_names[1],
    2: data.target_names[2]
})
sns.pairplot(df,hue="species")
plt.show()

