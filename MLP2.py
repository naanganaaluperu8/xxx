from sklearn.datasets import fetch_20newsgroups_vectorized
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from wordcloud import WordCloud

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


# ==========================================
# LOAD DATASET
# ==========================================

data = fetch_20newsgroups_vectorized()

X = data.data
y = data.target

print("Dataset Loaded")
print("Shape:", X.shape)


# ==========================================
# WORD CLOUD
# ==========================================

# Total frequency of each word
word_freq = np.asarray(X.sum(axis=0)).ravel()

# Feature names (words)
words = data.feature_names

# Create frequency dictionary
freq_dict = dict(zip(words, word_freq))

# Generate word cloud
wordcloud = WordCloud(
    width=1000,
    height=500,
    background_color='white'
).generate_from_frequencies(freq_dict)

# Plot word cloud
plt.figure(figsize=(14,7))

plt.imshow(wordcloud, interpolation='bilinear')

plt.axis("off")

plt.title("Most Frequent Words in Dataset")

plt.show()


# ==========================================
# TRAIN TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42
)

print("Train Test Split Completed")


# ==========================================
# MODEL TRAINING
# ==========================================

model = MLPClassifier(
    hidden_layer_sizes=(100, 50),
    activation='relu',
    solver='adam',
    max_iter=20,
    random_state=1
)

print("Training Started...")

model.fit(X_train, y_train)

print("Training Completed")


# ==========================================
# PREDICTION
# ==========================================

y_pred = model.predict(X_test)

print("Prediction Completed")


# ==========================================
# EVALUATION
# ==========================================

accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:", accuracy)

print("\nClassification Report:\n")

print(classification_report(
    y_test,
    y_pred
))


# ==========================================
# CONFUSION MATRIX
# ==========================================

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(10,8))

sns.heatmap(
    cm,
    annot=True,
    fmt='d',
    cmap='Blues'
)

plt.xlabel("Predicted")

plt.ylabel("Actual")

plt.title("Confusion Matrix")

plt.show()