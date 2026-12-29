class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        # 정렬한 뒤 양 끝에서 좁혀 온다. 가장 작은 수와 가장 큰 수의 합이 target보다 작으면 그 사이의 어떤 수와 짝지어도 작으므로 한꺼번에 센다
        # 시간 복잡도: O(n log n)
        nums.sort()
        count = 0
        left, right = 0, len(nums) - 1
        while left < right:
            if nums[left] + nums[right] < target:
                count += right - left
                left += 1
            else:
                right -= 1
        return count
