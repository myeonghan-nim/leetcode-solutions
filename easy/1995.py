class Solution:
    def countQuadruplets(self, nums: List[int]) -> int:
        # 조건을 nums[a] + nums[b] == nums[d] - nums[c]로 바꾼다. b를 오른쪽에서 왼쪽으로 옮기며 c = b + 1인 차이를 세어 두면 b보다 뒤에 있는 모든 (c, d)의 차이가 쌓인다
        # 시간 복잡도: O(n²)
        n = len(nums)
        diff_counts = Counter()
        count = 0
        for b in range(n - 3, 0, -1):
            c = b + 1
            for d in range(c + 1, n):
                diff_counts[nums[d] - nums[c]] += 1
            for a in range(b):
                count += diff_counts[nums[a] + nums[b]]
        return count
