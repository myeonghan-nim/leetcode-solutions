import pandas as pd


def dropMissingData(students: pd.DataFrame) -> pd.DataFrame:
    # dropna는 subset으로 정한 열에 값이 비어 있는 행을 지운다
    # 시간 복잡도: O(n)
    return students.dropna(subset=["name"])
