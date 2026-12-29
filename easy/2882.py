import pandas as pd


def dropDuplicateEmails(customers: pd.DataFrame) -> pd.DataFrame:
    # drop_duplicates는 subset으로 정한 열의 값이 같은 행 가운데 처음 나온 행만 남긴다
    # 시간 복잡도: O(n)
    return customers.drop_duplicates(subset=["email"])
