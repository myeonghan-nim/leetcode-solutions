class Solution:
    def countPrimeSetBits(self, left: int, right: int) -> int:
        # right가 10^6 이하라 켜진 비트 수는 20개를 넘지 않으므로, 20 이하의 소수 집합에 비트 수가 있는지만 본다
        # 시간 복잡도: O(right - left)
        primes = {2, 3, 5, 7, 11, 13, 17, 19}
        return sum(num.bit_count() in primes for num in range(left, right + 1))
