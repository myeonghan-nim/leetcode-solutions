class Solution:
    def isUgly(self, n: int) -> bool:
        # 2, 3, 5로 나누어떨어지는 만큼 모두 나눈 뒤 1이 남으면 다른 소인수가 없는 것이다
        # 시간 복잡도: O(log n)
        if n <= 0:
            return False
        for factor in (2, 3, 5):
            while n % factor == 0:
                n //= factor
        return n == 1
