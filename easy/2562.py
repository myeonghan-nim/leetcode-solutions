class Solution:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
        # 양 끝에서 가운데로 좁혀 오며 앞의 수와 뒤의 수를 이어 붙인 값을 더하고, 가운데에 하나가 남으면 그 수를 그대로 더한다
        # 시간 복잡도: O(n)
        total = 0
        left, right = 0, len(nums) - 1
        while left < right:
            total += int(str(nums[left]) + str(nums[right]))
            left += 1
            right -= 1
        if left == right:
            total += nums[left]
        return total
