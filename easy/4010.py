class Solution:
    def maxPairStrength(self, nums: List[int]) -> int:
        # 모든 쌍의 값을 구해 가장 큰 것을 고른다. 제곱한 최대공약수는 두 수의 곱을 언제나 나누어떨어지게 하므로 정수로 나눈다. M은 배열의 최댓값이다
        # 시간 복잡도: O(n² log M)
        return max(a * b // gcd(a, b) ** 2 for i, a in enumerate(nums) for b in nums[:i])
