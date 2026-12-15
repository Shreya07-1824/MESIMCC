import pandas as pd
df=pd.read_csv("D:\mesimcc\python\dec15\sales.csv")
print(df)


#calculate revenue fo reach order

df["Revenue"]=df["Quantity"]*df["Price"]
print(df)

#create category based on price
df["Price_Category"]=df["Price"].apply(
    lambda X:"Premium" if X>100
    else "Medium" if X>30
    else "Budget"
)
print(df[["Product","Price","Price_Category"]])

#calculate the discount and discounted price 
#10 % discount on all products

df["Discount"]=df["Price"]*0.10
df["Disc_Price"]=df["Price"]-df["Discount"]
print(df[["Product","Price","Discount","Disc_Price"]])


#appky categary speicfic discount
#ELectronics 10%
#furniture 15%
#office supplies 15%
#stationary 8%

disc_rates={
    "Electronics":0.10,
    "furniture":0.15,
    "Office Supplies":0.15,
    "Stationary":0.08,
}
df["Discount_Rate"]=df["Category"].map(disc_rates)
df["Final_Price"]=df["Price"]*(1-df["Discount_Rate"])
print(df[["Product","Category","Price","Discount_Rate","Final_Price"]])


#calculatre revenue category wise

Category_sales=df.groupby("Category")["Revenue"].sum()
print(Category_sales)


#calculate total quality sold category

Category_qty=df.groupby("Category")["Quantity"].sum()
print(Category_sales)


#Calculate multiple aggregate values
Category_report=df.groupby("Category").agg(
    Total_ord=("OrderID","count"),
    Total_qty=("Quantity","sum"),
    Total_rev=("Revenue","sum"),
    Avg_order_revenue=("Revenue","mean"),
    Avg_Unit_Price=("Price","mean")

)
print(Category_report.round(2))

#overall sales summary


print("Total Revenue:",df["Revenue"].sum())
print("Total Quantity sold:",df["Quantity"].sum())
print("Average revenue per order:",df["Revenue"].mean())
print("Highest order Revenue:",df["Revenue"].max())
print("Lowest order Revenue:",df["Revenue"].min())
print("Total Orders:",df["OrderID"].count())

#concatening


#merging two datafreames
students=pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["Shreya","Sakshi","Asha"]
})
Marks=pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[78,65,85],
    "DSA":[87,84,96],
    "ADBMS":[85,86,86],
    "NT":[74,65,68]
})

result=pd.merge(
    students,Marks,on="Rno"
)
print(result)

#inner join
r1=pd.merge(students,Marks,on="Rno",how="inner")
print(r1)

#left
r2=pd.merge(students,Marks,on="Rno",how="left")
print(r2)

#outer join
r3=pd.merge(students,Marks,on="Rno",how="outer")
print(r3)

#create date column

sensor_data=pd.DataFrame({
    "Date":[
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00",

    ],
    "Tempreture":[25,30,31,29,31],
    "Humidity":[65,60,58,63,61]
})
sensor_data["Date"]=pd.to_datetime(sensor_data["Date"])
print(sensor_data)

#extract date components
# Extract date and time components using .dt
sensor_data["Year"] = sensor_data["Date"].dt.year
sensor_data["Month"] = sensor_data["Date"].dt.month
sensor_data["Day"] = sensor_data["Date"].dt.day
sensor_data["Day_Name"] = sensor_data["Date"].dt.day_name()
sensor_data["Hour"] = sensor_data["Date"].dt.hour
sensor_data["Minute"] = sensor_data["Date"].dt.minute

sensor_data


#daily average temperature

sensor_data["Dateonly"]=sensor_data["Date"].dt
daily_avg=sensor_data.groupby(sensor_data["Date"].dt.date)["Tempreture"].mean()
print(daily_avg)

