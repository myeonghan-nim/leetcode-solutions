import pandas as pd


def createDataframe(student_data: List[List[int]]) -> pd.DataFrame:
    # 2차원 리스트의 안쪽 리스트 하나가 한 행이 되고, columns로 열 이름을 순서대로 붙인다
    # 시간 복잡도: O(n)
    return pd.DataFrame(student_data, columns=["student_id", "age"])
