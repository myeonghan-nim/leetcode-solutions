class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        # 정렬한 뒤 첫 수를 고정하고 나머지 두 수를 양 끝 포인터로 좁힌다. 합이 target보다 작으면 왼쪽을, 크면 오른쪽을 옮기면 되므로 쌍을 전부 볼 필요가 없다
        # 시간 복잡도: O(n^2)
        nums.sort()
        closest = nums[0] + nums[1] + nums[2]
        for i in range(len(nums) - 2):
            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == target:
                    return target
                if abs(total - target) < abs(closest - target):
                    closest = total
                if total < target:
                    left += 1
                else:
                    right -= 1
        return closest
