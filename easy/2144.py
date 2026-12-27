class Solution:
    def minimumCost(self, cost: List[int]) -> int:
        # 비싼 순으로 정렬해 두 개를 사고 그다음 것을 공짜로 받으면 공짜로 받는 사탕이 가장 비싸진다. 즉 정렬한 뒤 세 번째마다 하나씩 값을 뺀다
        # 시간 복잡도: O(n log n)
        cost.sort(reverse=True)
        return sum(cost) - sum(cost[2::3])
