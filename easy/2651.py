class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
        # 24시간제이므로 두 시간을 더한 값을 24로 나눈 나머지가 도착 시각이다
        # 시간 복잡도: O(1)
        return (arrivalTime + delayedTime) % 24
