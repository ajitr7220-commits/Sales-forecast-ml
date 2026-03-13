import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib

conn = sqlite3.connect("database/sales.db")

df = pd.read_sql("SELECT * FROM sales", conn)
conn.close()
df["Order Date"] = pd.to_datetime(df["Order Date"],dayfirst=True)
df['day'] = df["Order Date"].dt.day
df["month"] = df['Order Date'].dt.month

encoder = LabelEncoder()
df["Segment"] = encoder.fit_transform(df["Segment"])
df["Region"] = encoder.fit_transform(df["Region"])
df["Category"] = encoder.fit_transform(df["Category"])
df["Sub-Category"] = encoder.fit_transform(df["Sub-Category"])

x = df[["Segment", "Region", "Category", "Sub-Category", "day", "month"]]
y = df["Sales"]

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.2)
model = RandomForestRegressor()
model.fit(x_train,y_train)
print(model.score(x_train,y_train))
joblib.dump(model, "model/sales_model.pkl")