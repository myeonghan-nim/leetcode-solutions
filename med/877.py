class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        # 돌무더기 수가 짝수라 선공은 짝수 번째만, 또는 홀수 번째만 모두 가져갈 수 있다. 전체 합이 홀수라 둘 중 한쪽이 반드시 더 크므로 선공이 항상 이긴다
        # 시간 복잡도: O(1)
        return True
