class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        # 비트가 번갈아 나오면 n과 한 칸 민 n을 XOR한 값이 1로만 이루어지고, 1로만 이루어진 수는 1을 더하면 겹치는 비트가 없다
        # 시간 복잡도: O(1)
        ones = n ^ (n >> 1)
        return ones & (ones + 1) == 0
