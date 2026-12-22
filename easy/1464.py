class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # 모든 수가 1 이상이라 가장 큰 두 수를 고를 때 곱이 가장 크다
        # 시간 복잡도: O(n)
        first, second = nlargest(2, nums)
        return (first - 1) * (second - 1)
