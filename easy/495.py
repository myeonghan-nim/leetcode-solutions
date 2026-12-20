class Solution:
    def findPoisonedDuration(self, timeSeries: List[int], duration: int) -> int:
        # 각 공격은 다음 공격까지의 간격과 duration 중 작은 만큼만 중독 시간을 더하고, 마지막 공격은 duration을 온전히 더한다
        # 시간 복잡도: O(n)
        return sum(min(nxt - cur, duration) for cur, nxt in zip(timeSeries, timeSeries[1:])) + duration
