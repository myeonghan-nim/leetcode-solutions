import pandas as pd


def meltTable(report: pd.DataFrame) -> pd.DataFrame:
    # melt는 pivot의 반대다. product 열은 그대로 두고 나머지 분기 열을 행으로 풀어, 열 이름은 quarter에 값은 sales에 담는다
    # 시간 복잡도: O(n)
    return report.melt(id_vars=["product"], var_name="quarter", value_name="sales")
