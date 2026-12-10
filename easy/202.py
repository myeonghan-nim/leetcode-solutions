class Solution:
    def isHappy(self, n: int) -> bool:
        # 자릿수 제곱합을 반복하며 나온 수를 기억하고, 1에 닿기 전에 같은 수가 다시 나오면 순환이므로 행복한 수가 아니다
        # 시간 복잡도: O(log n)
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = sum(int(digit) ** 2 for digit in str(n))
        return n == 1
