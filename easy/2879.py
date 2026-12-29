import pandas as pd


def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
    # head(3)으로 앞의 세 행만 가져온다
    # 시간 복잡도: O(1)
    return employees.head(3)
