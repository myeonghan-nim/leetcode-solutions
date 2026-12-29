import pandas as pd


def fillMissingValues(products: pd.DataFrame) -> pd.DataFrame:
    # fillna(0)으로 quantity 열의 빈 값을 0으로 채워 다시 넣는다
    # 시간 복잡도: O(n)
    products["quantity"] = products["quantity"].fillna(0)
    return products
