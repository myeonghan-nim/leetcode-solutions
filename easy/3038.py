class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        # 첫 두 수의 합이 기준 점수다. 앞에서부터 두 개씩 묶어 합이 기준과 다른 묶음이 나올 때까지 센다
        # 시간 복잡도: O(n)
        score = nums[0] + nums[1]
        operations = 0
        for i in range(0, len(nums) - 1, 2):
            if nums[i] + nums[i + 1] != score:
                break
            operations += 1
        return operations
