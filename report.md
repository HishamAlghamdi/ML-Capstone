# Capstone Project Report

## 1. Introduction
I chose the IMDb movie review dataset to build a text classification project. The task is to predict whether a review is positive or negative using machine learning and a neural network.

## 2. Dataset Description
The dataset contains 50,000 IMDb reviews with labels: `1` for positive and `0` for negative. The data is balanced and covers real user reviews from the IMDb site.

## 3. Models Used
I trained three classical models: Logistic Regression, Random Forest, and KNN. Each model was evaluated with accuracy, precision, recall, and F1-score. I also built a neural network with dense layers and dropout.

## 4. Neural Network
The neural network used two dense layers with ReLU activation, dropout to reduce overfitting, and a sigmoid output for binary classification. It was trained for at least 10 epochs with a validation split.

## 5. Results & Comparison
The final comparison shows the neural network alongside the three classical models. Metrics, confusion matrices, and training curves were used to compare performance. The best model was selected based on F1-score and balanced accuracy.

## 6. What I Learned
I learned that text cleaning and TF-IDF vectorization are essential for NLP tasks. The neural network can improve results over the classical models when the text representation is strong, but simpler models are still valuable for quick comparison and explanation.
