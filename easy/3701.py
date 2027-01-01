class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        # 짝수 인덱스의 합에서 홀수 인덱스의 합을 뺀다
        # 시간 복잡도: O(n)
        return sum(nums[::2]) - sum(nums[1::2])
