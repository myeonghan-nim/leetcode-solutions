class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        # n이 짝수면 n이 이미 2의 배수이고, 홀수면 두 배를 해야 한다
        # 시간 복잡도: O(1)
        return n if n % 2 == 0 else 2 * n
