class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        # 수마다 횟수를 센 뒤, 서로 다른 횟수마다 제곱근까지 나눠 보며 소수인지 확인한다. 횟수를 모두 더해도 n 이하라 나눠 보는 횟수도 n을 넘지 않는다
        # 시간 복잡도: O(n)
        def is_prime(number: int) -> bool:
            return number > 1 and all(number % divisor for divisor in range(2, isqrt(number) + 1))

        return any(is_prime(count) for count in set(Counter(nums).values()))
