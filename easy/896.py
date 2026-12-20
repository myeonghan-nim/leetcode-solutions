class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        # 이웃한 두 수가 한 번도 줄지 않거나, 한 번도 늘지 않으면 단조다
        # 시간 복잡도: O(n)
        pairs = list(zip(nums, nums[1:]))
        return all(a <= b for a, b in pairs) or all(a >= b for a, b in pairs)
