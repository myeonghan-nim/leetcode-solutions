class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        # 원소마다 그 자리에서 끝나는 등차 구간과 시작하는 등차 구간의 길이를 미리 구한다. 한 원소를 바꾸면 구간 하나를 한 칸 늘리거나, 공차가 맞는 양옆 구간을 이어 붙일 수 있다
        # 시간 복잡도: O(n)
        n = len(nums)
        if n <= 2:
            return n

        ends = [1] + [2] * (n - 1)  # ends[i] = nums[i]에서 끝나는 가장 긴 등차 구간의 길이
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                ends[i] = ends[i - 1] + 1
        starts = [2] * (n - 1) + [1]  # starts[i] = nums[i]에서 시작하는 가장 긴 등차 구간의 길이
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                starts[i] = starts[i + 1] + 1

        best = min(n, max(ends) + 1)  # 가장 긴 구간 바로 옆 원소를 공차에 맞게 바꾸는 경우
        for i in range(1, n - 1):  # nums[i]를 양옆의 평균으로 바꿔 두 구간을 잇는 경우
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2:
                continue
            diff = gap // 2
            left = ends[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == diff else 1
            right = starts[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == diff else 1
            best = max(best, left + 1 + right)
        return best
