class Solution:
    def maxProduct(self, n: int) -> int:
        # 숫자는 모두 0 이상이므로 가장 큰 두 숫자를 곱한 값이 가장 크다
        # 시간 복잡도: O(log n)
        return prod(nlargest(2, map(int, str(n))))
