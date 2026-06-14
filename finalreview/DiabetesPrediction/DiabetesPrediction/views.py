from django.shortcuts import render
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.metrics import accuracy_score

def home(request):
    return render(request,'home.html')
def predict(request):
    return render(request,'predict.html')
def result(request):
    diabetes_data = pd.read_csv(r"C:\Users\Aditya Kumar\Desktop\secondreview\diabetes.csv")
    diabetes_data_copy = diabetes_data.copy(deep=True)
    processed_data = diabetes_data_copy
    X = processed_data.drop('Outcome', axis=1)
    y = processed_data['Outcome']
    X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.4, random_state=8)
    X_valid, X_test, y_valid, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=8)

    extra_trees_classifier = ExtraTreesClassifier(random_state=100)
    extra_trees_classifier.fit(X_train, y_train)

    y_valid_pred = extra_trees_classifier.predict(X_valid)
    valid_accuracy = accuracy_score(y_valid, y_valid_pred)
    y_test_pred = extra_trees_classifier.predict(X_test)


    val1 = float(request.GET['n1'])
    val2 = float(request.GET['n2'])
    val3 = float(request.GET['n3'])
    val4 = float(request.GET['n4'])
    val5 = float(request.GET['n5'])
    val6 = float(request.GET['n6'])
    val7 = float(request.GET['n7'])
    val8 = float(request.GET['n8'])

    pred=extra_trees_classifier.predict([[val1,val2,val3,val4,val5,val6,val7,val8]])

    result1=""
    if pred==[1]:
        result1="Positive"
    else:
        result1="Negative"
    return render(request,"predict.html",{"result2":result1})