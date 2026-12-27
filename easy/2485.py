class Solution:
    def pivotInteger(self, n: int) -> int:
        # 1부터 x까지의 합과 x부터 n까지의 합이 같다는 식을 정리하면 x² = n(n + 1) / 2가 되므로, 이 값이 제곱수인지 확인한다
        # 시간 복잡도: O(1)
        total = n * (n + 1) // 2
        x = isqrt(total)
        return x if x * x == total else -1
