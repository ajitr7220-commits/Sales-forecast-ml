# Sales Forecasting using SQL and Machine Learning

## Overview

This project builds a simple **sales prediction system** using **SQL, Python, and Machine Learning**.
The model predicts **expected sales revenue** based on historical sales data.

It demonstrates a typical **ML pipeline used in companies**:
data extraction → preprocessing → model training → prediction.

---

## Dataset

The dataset contains historical sales records with features like:

* Segment
* Region
* Category
* Sub-Category
* Order Date
* Sales (target variable)

The goal is to predict **Sales revenue**.

---

## Project Workflow

```text
CSV Dataset
    ↓
SQL Database (SQLite)
    ↓
Data Extraction with SQL
    ↓
Feature Engineering
    ↓
RandomForest ML Model
    ↓
Sales Prediction
```

---

## Project Structure

```text
sales-forecast-ml
│
├── data/
│   └── sales.csv
├── database/
│   └── sales.db
├── model/
│   └── sales_model.pkl
├── scripts/
│   ├── load_data.py
│   ├── train_model.py
│   └── predict.py
└── README.md
```

---

## Technologies

* Python
* SQL (SQLite)
* Pandas
* Scikit-learn

---

## Example Prediction

Input features:

```text
Segment: Consumer
Region: West
Category: Furniture
Sub-Category: Chairs
Month: 5
Day: 10
```

Output:

```text
Predicted Sales: 245.6
```

---

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
python scripts/train_model.py
```

Run prediction:

```bash
python scripts/predict.py
```

---

## Author

Ajit Rout
