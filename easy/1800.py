class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        # 앞의 값보다 크면 현재 구간의 합에 더하고, 아니면 그 값부터 구간을 새로 시작하면서 가장 큰 합을 기록한다
        # 시간 복잡도: O(n)
        best = current = 0
        # 모든 값이 양수이므로 0으로 시작하면 첫 값도 증가로 처리된다
        prev = 0
        for num in nums:
            current = current + num if num > prev else num
            best = max(best, current)
            prev = num
        return best
