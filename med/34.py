class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        # 이분 탐색을 두 번 한다. bisect_left는 target 이상인 값이 처음 나오는 위치를, bisect_right는 target보다 큰 값이 처음 나오는 위치를 주므로 그 사이가 target이 놓인 구간이다
        # 시간 복잡도: O(log n)
        start = bisect_left(nums, target)
        if start == len(nums) or nums[start] != target:
            return [-1, -1]
        return [start, bisect_right(nums, target) - 1]
