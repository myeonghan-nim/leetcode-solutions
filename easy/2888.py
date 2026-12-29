import pandas as pd


def concatenateTables(df1: pd.DataFrame, df2: pd.DataFrame) -> pd.DataFrame:
    # concat은 기본값이 세로 방향이라 df1의 행 아래에 df2의 행을 이어 붙인다
    # 시간 복잡도: O(n + m)
    return pd.concat([df1, df2])
