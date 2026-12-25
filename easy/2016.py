class Solution:
    def maximumDifference(self, nums: List[int]) -> int:
        # 지금까지 본 값 중 가장 작은 값을 기억해 두고, 현재 값이 그보다 클 때만 차이로 답을 갱신한다
        # 시간 복잡도: O(n)
        max_diff = -1
        lowest = nums[0]
        for num in nums[1:]:
            if num > lowest:
                max_diff = max(max_diff, num - lowest)
            else:
                lowest = num
        return max_diff
