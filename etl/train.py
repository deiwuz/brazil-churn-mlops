import pandas as pd
from pathlib import Path


def main():
    data_path = Path("./data/olist_orders_dataset.csv")
    df = pd.read_csv(data_path)
    df["is_churn"] = df["order_status"] == "canceled"
    print(df.sample(20))
    

if __name__ == "__main__":
    main()
    