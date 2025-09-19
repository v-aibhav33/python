import pandas as pd
data ={
    "Name":["Vaibhav","Adarsh","Gopal"],
    "Age":[23,22,30],
    "City":["Lucknow","Delhi","Noida"]
}
df= pd.DataFrame(data)
# print(df)
# df.to_csv("output.csv",index=False)  
# print(df.info())
# print(df.describe())
column = df["Name"]
# print(column)
filter = df[df["Age"]>25]
print(filter)
