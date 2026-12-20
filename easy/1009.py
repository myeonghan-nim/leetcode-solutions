class Solution:
    def bitwiseComplement(self, n: int) -> int:
        # n의 비트 수만큼 1로 채운 수와 XOR하면 모든 비트가 뒤집히며, 0은 비트가 한 자리이므로 따로 1을 돌려준다
        # 시간 복잡도: O(1)
        if n == 0:
            return 1
        return n ^ ((1 << n.bit_length()) - 1)
