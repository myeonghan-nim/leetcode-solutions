class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        # 빈 병 numExchange개를 새 병 하나로 바꾸면 빈 병이 numExchange - 1개 줄어드는 셈이고, 마지막 빈 병 하나는 늘 남으므로 나눗셈 한 번으로 구한다
        # 시간 복잡도: O(1)
        return numBottles + (numBottles - 1) // (numExchange - 1)
