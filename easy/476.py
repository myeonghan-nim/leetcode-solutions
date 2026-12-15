class Solution:
    def findComplement(self, num: int) -> int:
        # num의 비트 길이만큼 1로 채운 마스크와 XOR하면 그 범위의 비트만 모두 뒤집힌다
        # 시간 복잡도: O(1)
        return num ^ ((1 << num.bit_length()) - 1)
