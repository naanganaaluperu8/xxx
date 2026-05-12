from sklearn.datasets import fetch_20newsgroups
from sklearn.neural_network import MLPClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import PCA
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.model_selection import train_test_split

import matplotlib.pyplot as plt
import seaborn as sns

# Categories
categories = [
    'sci.space',
    'rec.sport.hockey',
    'comp.graphics'
]

# Load dataset
data = fetch_20newsgroups(
    subset='train',
    categories=categories
)

x = data.data
y = data.target

# TF-IDF
vectorizer = TfidfVectorizer()

x_vec = vectorizer.fit_transform(x)

# PCA Visualization
pca = PCA(n_components=2)

x_pca = pca.fit_transform(x_vec.toarray())

plt.figure(figsize=(6,5))

plt.scatter(
    x_pca[:,0],
    x_pca[:,1],
    c=y
)

plt.title("PCA Visualization")

plt.xlabel("PC1")
plt.ylabel("PC2")

plt.show()

# Split
x_train, x_test, y_train, y_test = train_test_split(
    x_vec,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = MLPClassifier(max_iter=50)

model.fit(x_train, y_train)

# Prediction
y_pred = model.predict(x_test)

# Accuracy
print("Accuracy Score:",
      accuracy_score(y_test, y_pred))

# Report
print(classification_report(
    y_test,
    y_pred,
    target_names=data.target_names
))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

sns.heatmap(
    cm,
    annot=True,
    fmt='d'
)

plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.title("Confusion Matrix")

plt.show()