class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        # 전체 합을 알면 왼쪽 합만 누적해도 오른쪽 합을 바로 구할 수 있으므로, 두 합이 같아지는 첫 위치를 찾는다
        # 시간 복잡도: O(n)
        total = sum(nums)
        left_sum = 0
        for index, num in enumerate(nums):
            if left_sum == total - left_sum - num:
                return index
            left_sum += num
        return -1
