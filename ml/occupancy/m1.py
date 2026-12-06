import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,confusion_matrix
from sklearn.tree import DecisionTreeClassifier

data=pd.read_csv("datatraining.txt")
print(data.isnull().sum())
data=data.dropna()
data=data.drop_duplicates()
x=data[["Temperature","Humidity","Light","CO2"]]
y= data["Occupancy"]
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)
model=DecisionTreeClassifier()
model.fit(x_train,y_train)
y_pred=model.predict(x_test)
accuracy=accuracy_score(y_test,y_pred)
print("Accuracy:",accuracy*100)
cm=confusion_matrix(y_test,y_pred)
print("Confusion Matrix:")
print(cm)
print(data)
temp=float(input("Enter temp:"))
humid=float(input("Enter humidity:"))
light=float(input("Enter light"))
co=float(input("Enter Co2:"))
nd=pd.DataFrame({
    "Temperature":[temp],
    "Humidity":[humid],
    "Light":[light],
    "CO2":[co]
})
a=model.predict(nd)
if a[0]==1:
    print("yes")
else:
    print("no")