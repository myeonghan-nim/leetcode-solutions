class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        # 가운데 수 nums[j]를 정하면 양옆은 각각 왼쪽과 오른쪽의 최솟값이 가장 좋다. 오른쪽 최솟값은 미리 구해 두고, 왼쪽 최솟값은 j를 옮기며 갱신한다
        # 시간 복잡도: O(n)
        n = len(nums)
        suffix_min = [inf] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix_min[i] = min(suffix_min[i + 1], nums[i])
        best = inf
        prefix_min = nums[0]
        for j in range(1, n - 1):
            if prefix_min < nums[j] > suffix_min[j + 1]:
                best = min(best, prefix_min + nums[j] + suffix_min[j + 1])
            prefix_min = min(prefix_min, nums[j])
        return best if best < inf else -1
