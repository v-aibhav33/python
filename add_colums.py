import pandas as pd
data ={
  "Name":["vaibhav","Gopal","Adarsh","Shiva","Lovish"],
  "Age":[12,15,20,25,30],
  "City":["Delhi","Noida","Lucnow","Mumbai","Goa"]

}
df= pd.DataFrame(data)
# print(df)
# df["Salary"]=df["Age"]*100
df.insert(3,"Salary",df["Age"]*100)
# print(df)
df.loc[3,"Salary"]= 15500
# print(df)
# full colums update
df["Salary"]=df["Salary"]*0.5
# print(df)
df.drop( columns =["Salary"],inplace=True)
# print(df)
# sort
df_sorted_index = df.sort_index()

df.sort_values[by=="Age",ascending==True,inplace==True]
print(df)