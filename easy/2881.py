import pandas as pd


def createBonusColumn(employees: pd.DataFrame) -> pd.DataFrame:
    # 없는 열 이름에 값을 넣으면 새 열이 생긴다. salary 열 전체에 2를 곱한 결과를 bonus 열로 넣는다
    # 시간 복잡도: O(n)
    employees["bonus"] = employees["salary"] * 2
    return employees
