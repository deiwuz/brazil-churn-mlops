import pandas as pd
import numpy as np
from pathlib import Path

def main():
    data_path = Path("./data/olist_customers_dataset.csv")
    df = pd.read_csv(data_path)
    print(df.head())
    


if __name__ == "__main__":
    main()
