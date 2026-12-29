class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        # 1을 먼저, 그다음 0을 고르고, 그래도 모자랄 때만 -1을 고른다
        # 시간 복잡도: O(1)
        if k <= numOnes + numZeros:
            return min(k, numOnes)
        return numOnes - (k - numOnes - numZeros)
