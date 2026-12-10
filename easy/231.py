class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        # 2의 거듭제곱은 양수이고 1인 비트가 하나뿐이라, n - 1과 AND하면 그 비트가 사라져 0이 된다
        # 시간 복잡도: O(1)
        return n > 0 and n & (n - 1) == 0
