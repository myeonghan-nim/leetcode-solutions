class Solution:
    def minAbsoluteDifference(self, nums: List[int]) -> int:
        # 1과 2가 마지막으로 나온 위치를 기억해 두고, 둘 중 하나를 만날 때마다 가장 가까운 상대와의 거리를 구한다
        # 시간 복잡도: O(n)
        last_index = {1: -inf, 2: -inf}
        min_diff = inf
        for i, num in enumerate(nums):
            if num == 0:
                continue
            last_index[num] = i
            min_diff = min(min_diff, i - last_index[3 - num])  # 3 - num은 1이면 2, 2면 1이 된다
        return min_diff if min_diff < inf else -1
