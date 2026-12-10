class Solution:
    def hammingWeight(self, n: int) -> int:
        # 정수의 1인 비트 수를 세어 주는 int.bit_count()를 그대로 쓴다
        # 시간 복잡도: O(1)
        return n.bit_count()
