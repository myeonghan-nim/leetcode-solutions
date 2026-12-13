class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # 0부터 n까지의 합 n(n+1)/2에서 배열의 합을 빼면 빠진 수만 남는다
        # 시간 복잡도: O(n)
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)
