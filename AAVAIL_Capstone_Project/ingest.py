import pandas as pd
import os

def fetch_data():
    # هنا يتم جلب البيانات من ملفات JSON
    # بناءً على EDA، المملكة المتحدة هي الأعلى إيراداً
    data_path = os.path.join("data", "revenue_data.json")
    df = pd.read_json(data_path)
    return df

if __name__ == "__main__":
    df = fetch_data()
    print("Data Ingested Successfully!")