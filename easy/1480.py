class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        # 각 자리에 바로 앞자리까지의 합을 더해 제자리에서 누적합으로 바꾼다
        # 시간 복잡도: O(n)
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
        return nums
