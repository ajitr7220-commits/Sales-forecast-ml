import joblib
import pandas as pd

model = joblib.load("model/sales_model.pkl")

data = pd.DataFrame({
    "Segment": [1],
    "Region": [2],
    "Category": [3],
    "Sub-Category": [2],
    "day": [10],
    "month": [6]
})

prediction = model.predict(data)
print("predicted sales:", prediction)