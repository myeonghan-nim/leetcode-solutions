import pandas as pd


def getDataframeSize(players: pd.DataFrame) -> List[int]:
    # shape이 (행 수, 열 수) 튜플을 담고 있으므로 리스트로만 바꾼다
    # 시간 복잡도: O(1)
    return list(players.shape)
