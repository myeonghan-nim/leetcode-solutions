class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        # 2의 거듭제곱 중에서 유일한 1비트가 짝수 번째 자리(0x55555555의 1 자리)에 있어야 4의 거듭제곱이다
        # 시간 복잡도: O(1)
        return n > 0 and n & (n - 1) == 0 and n & 0x55555555 != 0
