class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        # 공약수는 최대공약수 g의 약수와 같다. g의 약수는 i와 g // i가 짝을 이루므로 제곱근까지만 돌며 둘씩 세고, 제곱근 자신은 한 번만 센다
        # 시간 복잡도: O(√min(a, b))
        g = gcd(a, b)
        count = 0
        for i in range(1, isqrt(g) + 1):
            if g % i == 0:
                count += 1 if i * i == g else 2
        return count
