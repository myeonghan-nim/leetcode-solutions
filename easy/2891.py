import pandas as pd


def findHeavyAnimals(animals: pd.DataFrame) -> pd.DataFrame:
    # 무게가 100보다 큰 행만 고르고, 무게 내림차순으로 정렬한 뒤 name 열만 남기는 세 단계를 한 줄로 이어 쓴다
    # 시간 복잡도: O(n log n)
    return animals[animals["weight"] > 100].sort_values("weight", ascending=False)[["name"]]
