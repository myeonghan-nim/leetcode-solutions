class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # 정렬된 배열에서 가운데 값과 비교해 target이 있을 수 있는 절반으로 범위를 줄인다
        # 시간 복잡도: O(log n)
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
