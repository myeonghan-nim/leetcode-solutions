import pandas as pd


def selectData(students: pd.DataFrame) -> pd.DataFrame:
    # loc에 행 조건과 열 이름 목록을 함께 넘겨, student_id가 101인 행의 name과 age만 고른다
    # 시간 복잡도: O(n)
    return students.loc[students["student_id"] == 101, ["name", "age"]]
