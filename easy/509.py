class Solution:
    def fib(self, n: int) -> int:
        # 직전 두 값만 들고 앞으로 n번 밀어 F(n)을 구한다
        # 시간 복잡도: O(n)
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a
