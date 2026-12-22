class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        # 같은 수가 나올 때마다 앞서 나온 개수만큼 쌍이 생긴다
        # 시간 복잡도: O(n)
        seen = Counter()
        pairs = 0
        for num in nums:
            pairs += seen[num]
            seen[num] += 1
        return pairs
