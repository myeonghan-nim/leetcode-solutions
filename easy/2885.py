import pandas as pd


def renameColumns(students: pd.DataFrame) -> pd.DataFrame:
    # rename의 columns에 {원래 이름: 새 이름} 사전을 넘겨 열 이름을 바꾼다
    # 시간 복잡도: O(n)
    return students.rename(columns={"id": "student_id", "first": "first_name", "last": "last_name", "age": "age_in_years"})
