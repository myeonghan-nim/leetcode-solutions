class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        # 바로 앞 원소와의 차이 중 가장 큰 값을 찾는다. nums[-1]이 마지막 원소라서 첫 원소와 마지막 원소의 쌍도 함께 비교된다
        # 시간 복잡도: O(n)
        return max(abs(nums[i] - nums[i - 1]) for i in range(len(nums)))
