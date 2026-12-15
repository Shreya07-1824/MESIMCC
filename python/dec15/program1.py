import pandas as pd
# df=pd.read_csv("D:\mesimcc\python\dec15\sales.csv")
# print(df)
# print(df.head())
# print(df.tail())#display last 5 records
# print(df.shape)#check no of rows and columns
# print(df.info())#understand column datattype and not null values 
# print(df.describe())#statistical summary of dataset
# print(df["Category"].unique())#unique category
# print(df["Category"].value_counts())#count occurence of each unique category


# #Sort based on multiplae column

# sort_df=df.sort_values(
#     by=["Category","Price"],
    
# )

# #calculate total sales
# df=pd.DataFrame({"product"})


#handling missing values and duplicate data

data={
    "Name":["Rohan","Harshita","Chitra","Rohan","Ameya","Chitra"],
    "Marks":[85,75,74,85,91,74],
    "Attendance":[72,56,None,85,72,None]
}

df=pd.DataFrame(data)
print(df)

#identify missing values
print(df.isnull())


#Count the mising values column wise
print(df.isnull().sum())


#remove records containing missing values
clean_df=df.dropna()
print(clean_df)


#fill missing values
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df["Attendance"]=df["Attendance"].fillna(df["Attendance"].mean())
# df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
print(df)

#identify duplicate records

print(df.duplicated())

#remove duplicate records
df=df.drop_duplicates()
print(df)