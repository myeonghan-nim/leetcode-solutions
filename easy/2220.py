class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        # XOR을 하면 두 수가 서로 다른 비트만 1로 남으므로, 그 1의 개수가 뒤집어야 할 비트의 수다
        # 시간 복잡도: O(1)
        return (start ^ goal).bit_count()
