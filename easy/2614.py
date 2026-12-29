class Solution:
    def diagonalPrime(self, nums: List[List[int]]) -> int:
        # 두 대각선의 수만 살펴보고, 지금까지의 최댓값보다 큰 수만 제곱근까지 나누어 보며 소수인지 확인한다. m은 수의 최댓값이다
        # 시간 복잡도: O(n·√m)
        def is_prime(value: int) -> bool:
            if value < 2:
                return False
            return all(value % divisor for divisor in range(2, isqrt(value) + 1))

        n = len(nums)
        largest = 0
        for i in range(n):
            for value in (nums[i][i], nums[i][n - 1 - i]):
                if value > largest and is_prime(value):
                    largest = value
        return largest
