class Solution:
    def peakValleyDifference(self, nums: List[int]) -> int:
        # 양 끝을 뺀 원소를 두 이웃과 비교해, 둘 다보다 크면 더하고 둘 다보다 작으면 뺀다
        # 시간 복잡도: O(n)
        difference = 0
        for left, num, right in zip(nums, nums[1:], nums[2:]):
            if num > max(left, right):
                difference += num
            elif num < min(left, right):
                difference -= num
        return difference
