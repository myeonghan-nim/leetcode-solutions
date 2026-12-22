class Solution:
    def minCostToMoveChips(self, position: list[int]) -> int:
        # 2칸 이동은 공짜라 짝수 자리끼리, 홀수 자리끼리는 비용 없이 모이므로, 마지막에 둘 중 적은 쪽을 1칸씩 옮기면 된다
        # 시간 복잡도: O(n)
        odd_count = sum(pos % 2 for pos in position)
        return min(odd_count, len(position) - odd_count)
