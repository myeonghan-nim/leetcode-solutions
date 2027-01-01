class Solution:
    def firstStableIndex(self, nums: List[int], k: int) -> int:
        # 인덱스마다 오른쪽 끝까지의 최솟값을 미리 구해 두고, 왼쪽부터 최댓값을 갱신하며 차이가 k 이하인 첫 인덱스를 찾는다
        # 시간 복잡도: O(n)
        suffix_min = nums[:]
        for i in range(len(nums) - 2, -1, -1):
            suffix_min[i] = min(suffix_min[i], suffix_min[i + 1])

        prefix_max = 0
        for i, num in enumerate(nums):
            prefix_max = max(prefix_max, num)
            if prefix_max - suffix_min[i] <= k:
                return i
        return -1
