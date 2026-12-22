class Solution:
    def minSubsequence(self, nums: list[int]) -> list[int]:
        # 큰 수부터 고를수록 적은 개수로 합이 커지므로, 내림차순으로 고르다가 고른 합이 남은 합을 넘는 순간 멈춘다
        # 시간 복잡도: O(n log n)
        nums.sort(reverse=True)
        remaining = sum(nums)
        picked = 0
        for i, num in enumerate(nums):
            picked += num
            remaining -= num
            if picked > remaining:
                return nums[: i + 1]
