import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_excel("titanic_data.xlsx")
data
print(data.head())
print(data.tail())
print(data.shape)
print(data.columns.to_list())
print(data.describe())
print(data.dtypes)
print(data.isnull().sum())
data=data.drop(columns=["Cabin"])
print(data.shape)
data["Age"] = data["Age"].fillna(data["Age"].mean())
print(data.isnull().sum())
data["Embarked"] = data["Embarked"].fillna(data["Embarked"].mode()[0])
print(data.isnull().sum())

plt.figure(figsize=(6,4))
data["Survived"].value_counts().plot(kind="bar",color=["red", "green"])
plt.title("Matplotlib Bar Chart")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.savefig("graph1.png")
plt.show()

plt.figure(figsize=(10,5))
data["Sex"].value_counts().plot(kind="pie", autopct="%1.1f%%", colors=["skyblue", "pink"])
plt.title("pie Chart")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.savefig("graph2.png")
plt.show()

plt.figure(figsize=(10,30))
sns.countplot(data=data,x="Sex",hue="Survived",palette="Set2")
plt.title("seaborn")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.savefig("seaborn_img.png")
plt.show()

plt.figure(figsize=(10,30))
sns.heatmap(data[["Survived","Pclass","Age","Fare"]].corr(),annot=True, cmap="coolwarm")
plt.title("heatmap")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.savefig("heatmap_img.png")
plt.show()


