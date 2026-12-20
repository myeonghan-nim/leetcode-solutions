class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # 각 계단에 도착하는 최소 비용은 한 칸 아래와 두 칸 아래에서 올라오는 비용 중 작은 값이므로 직전 두 값만 들고 간다
        # 시간 복잡도: O(n)
        two_below = one_below = 0
        for i in range(2, len(cost) + 1):
            two_below, one_below = one_below, min(one_below + cost[i - 1], two_below + cost[i - 2])
        return one_below
