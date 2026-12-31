class Solution:
    def minChanges(self, n: int, k: int) -> int:
        # 1을 0으로만 바꿀 수 있으므로 k의 1은 모두 n에도 있어야 한다. 그렇다면 두 수에서 서로 다른 비트의 개수가 답이다
        # 시간 복잡도: O(log n)
        if n & k != k:
            return -1
        return (n ^ k).bit_count()
