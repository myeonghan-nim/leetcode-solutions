class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        # XOR은 두 비트가 다른 자리만 1로 남기므로, 그 결과의 1의 개수가 곧 해밍 거리다
        # 시간 복잡도: O(1)
        return (x ^ y).bit_count()
