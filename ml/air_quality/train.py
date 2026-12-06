import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,confusion_matrix

data=pd.read_csv("city_day.csv")
data=pd.DataFrame(data)
print(data.isnull().sum())
data=data.dropna()
print(data.isnull().sum())
data=data.drop_duplicates()

x=data[["PM2.5","PM10","NO2","CO","SO2","O3"]]
y=data["AQI_Bucket"]

x_train,x_test,y_train,y_test=train_test_split(x,y,train_size=0.2)
model=RandomForestClassifier()
model.fit(x_train,y_train)
ypred=model.predict(x_test)
accuracy=accuracy_score(y_test,ypred)
print("Accuracy:",accuracy*100)
cm=confusion_matrix(y_test,ypred)
print("Confusion Matrix")
print(cm)
print(data)
pm2=float(input("Enter pm2.5:"))
pm10=float(input("PM10:"))
no=float(input("NO2:"))
co=float(input("CO:"))
so=float(input("So2:"))
o=float(input("O3:"))
new_data=pd.DataFrame({
    "PM2.5":[pm2],
    "PM10":[pm10],
    "NO2":[no],
    "CO":[co],
    "SO2":[so],
    "O3":[o]
})

r=model.predict(new_data)
if(r[0]=="Good"):
    print("Good")
elif(r[0]=="Satisfactory"):
    print("Satisfactory")
elif(r[0]=="Moderate"):
    print("Moderate")
elif(r[0]=="Poor"):
    print("Poor")
elif(r[0]=="Very Poor"):
    print("Very Poor")
elif(r[0]=="Severe"):
    print("Severe")
else:
    print("invalid")

import pickle
pickle.dump(model,open("model.pkl","wb"))
print("Model saved")
