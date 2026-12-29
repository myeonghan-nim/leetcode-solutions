class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        # 제한 없이 나누는 방법에서 한 명이 limit을 넘는 경우를 빼고, 두 번 빠진 두 명이 넘는 경우를 더하고, 세 명이 넘는 경우를 다시 뺀다. 넘는 아이에게는 limit + 1개를 먼저 준 셈으로 센다
        # 시간 복잡도: O(1)
        def ways(candies: int) -> int:
            # 사탕 사이에 칸막이 2개를 놓는 조합의 수다
            return (candies + 2) * (candies + 1) // 2 if candies >= 0 else 0

        over = limit + 1
        return ways(n) - 3 * ways(n - over) + 3 * ways(n - 2 * over) - ways(n - 3 * over)
