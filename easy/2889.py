import pandas as pd


def pivotTable(weather: pd.DataFrame) -> pd.DataFrame:
    # pivot으로 month를 행, city를 열로 삼고 그 칸에 temperature를 채운다. 행과 열은 이름순으로 정렬되어 나온다
    # 시간 복잡도: O(n log n)
    return weather.pivot(index="month", columns="city", values="temperature")
