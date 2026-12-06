import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score,confusion_matrix

data=pd.read_csv("datatraining.txt")
print(data.isnull().sum())
data=data.drop_duplicates()
print(data)
x=data[["Temperature","Humidity","Light","CO2"]]
y=data["Occupancy"]

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)

model=DecisionTreeClassifier()
model.fit(x_train,y_train)
y_pred=model.predict(x_test)
accuracy=accuracy_score(y_test,y_pred)
print("Accuracy:",accuracy*100)
cm=confusion_matrix(y_test,y_pred)
print("Confusion matrix:")
print(cm)
temp=float(input("Enter temp:"))
humidity=float(input("Enter humidity"))
light=float(input("Enter light"))
c02=float(input("Enter co2:"))

new_data=pd.DataFrame({
    "Temperature":[temp],
    "Humidity":[humidity],
    "Light":[light],
    "CO2":[c02]
})

result=model.predict(new_data)
if result[0]==1:
    print("Occupied")
else:
    print("not occupied")
