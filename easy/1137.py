class Solution:
    def tribonacci(self, n: int) -> int:
        # 직전 세 항만 들고 가며 다음 항을 세 항의 합으로 만든다
        # 시간 복잡도: O(n)
        a, b, c = 0, 1, 1
        for _ in range(n):
            a, b, c = b, c, a + b + c
        return a
