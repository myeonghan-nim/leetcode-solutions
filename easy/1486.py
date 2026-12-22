class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        # 모든 수를 2로 나누면 연속한 정수가 되고, 0부터 x까지의 XOR은 x % 4에 따라 바로 나온다. 맨 아래 비트는 start가 홀수이고 n도 홀수일 때만 1이다
        # 시간 복잡도: O(1)
        def xor_upto(x):
            return [x, 1, x + 1, 0][x % 4]

        half = start // 2
        low_bit = start & n & 1
        return (xor_upto(half - 1) ^ xor_upto(half + n - 1)) * 2 + low_bit
