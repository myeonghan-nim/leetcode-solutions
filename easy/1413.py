class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        # 누적합이 가장 낮아지는 지점에서도 1 이상이어야 하므로, 누적합의 최솟값을 1로 끌어올리는 값이 시작값이다
        # 시간 복잡도: O(n)
        total = lowest = 0
        for num in nums:
            total += num
            lowest = min(lowest, total)
        return 1 - lowest
