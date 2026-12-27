class Solution:
    def countHillValley(self, nums: List[int]) -> int:
        # 이웃한 같은 값은 한 덩어리이므로 덩어리의 마지막 원소에서만 판단한다. 왼쪽 이웃으로는 직전 덩어리의 값(prev)을 기억해 두고, 양쪽보다 크거나 양쪽보다 작은지 확인한다
        # 시간 복잡도: O(n)
        count = 0
        prev = nums[0]
        for i in range(1, len(nums) - 1):
            if nums[i] == nums[i + 1]:
                continue
            if prev < nums[i] > nums[i + 1] or prev > nums[i] < nums[i + 1]:
                count += 1
            prev = nums[i]
        return count
