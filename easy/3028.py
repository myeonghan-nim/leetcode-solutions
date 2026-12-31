class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        # 이동할 때마다 위치에 더하고, 이동을 마친 위치가 0인 횟수를 센다
        # 시간 복잡도: O(n)
        position = count = 0
        for num in nums:
            position += num
            count += position == 0
        return count
