class Solution:
    def distributeCandies(self, candyType: List[int]) -> int:
        # 먹을 수 있는 개수 n / 2와 사탕 종류 수 중 작은 쪽이 먹을 수 있는 최대 종류 수다
        # 시간 복잡도: O(n)
        return min(len(candyType) // 2, len(set(candyType)))
