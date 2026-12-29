import pandas as pd


def modifySalaryColumn(employees: pd.DataFrame) -> pd.DataFrame:
    # 열에 수를 곱하면 모든 행에 한꺼번에 적용되므로, salary 열을 2배 한 값으로 바꿔 넣는다
    # 시간 복잡도: O(n)
    employees["salary"] *= 2
    return employees
