class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        # 70까지는 fastRate로, 그 뒤로는 slowRate로 오를 수 있는 만큼 한꺼번에 계산하고 100에서 막는다
        # 시간 복잡도: O(1)
        fast_levels = min(max(70 - x, 0), t // fastRate)
        remaining = t - fast_levels * fastRate
        # 70에 못 미쳤다면 남은 시간이 fastRate보다 짧고 slowRate는 그 이상이라, 아래 나눗셈이 0이 되어 더 오르지 않는다
        return min(100, x + fast_levels + remaining // slowRate)
