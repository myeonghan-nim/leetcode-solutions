import pandas as pd


def changeDatatype(students: pd.DataFrame) -> pd.DataFrame:
    # astype(int)로 grade 열의 실수를 정수로 바꿔 다시 넣는다
    # 시간 복잡도: O(n)
    students["grade"] = students["grade"].astype(int)
    return students
