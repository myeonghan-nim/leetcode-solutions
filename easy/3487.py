class Solution:
    def maxSum(self, nums: List[int]) -> int:
        # 마음대로 지울 수 있으므로 서로 다른 양수를 하나씩만 남겨 모두 더한다. 양수가 없으면 가장 큰 수 하나를 고른다
        # 시간 복잡도: O(n)
        return sum({num for num in nums if num > 0}) or max(nums)
