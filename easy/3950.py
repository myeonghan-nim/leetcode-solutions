class Solution:
    def consecutiveSetBits(self, n: int) -> bool:
        # n과 n을 한 칸 민 값을 AND하면 이웃한 두 비트가 모두 1인 자리만 1로 남는다. 그런 자리가 정확히 하나인지 확인한다
        # 시간 복잡도: O(1)
        return (n & (n >> 1)).bit_count() == 1
