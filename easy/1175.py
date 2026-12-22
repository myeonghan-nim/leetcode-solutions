class Solution:
    def numPrimeArrangements(self, n: int) -> int:
        # 소수는 소수 자리끼리, 나머지는 나머지 자리끼리만 자리를 바꿀 수 있으므로 소수가 p개일 때 p! * (n - p)!가지다
        # 시간 복잡도: O(n√n)
        MOD = 10**9 + 7
        prime_count = sum(all(num % divisor for divisor in range(2, isqrt(num) + 1)) for num in range(2, n + 1))
        return math.factorial(prime_count) * math.factorial(n - prime_count) % MOD
