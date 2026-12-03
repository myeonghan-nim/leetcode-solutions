class Solution:
    def minOperations(self, nums: List[int]) -> int:
        # 왼쪽부터 보며 '마지막 값이 v일 때의 최소 비용'을 오르막 구간과 내리막 구간으로 나눠 DP한다. 오르막은 더 작은 값에서, 내리막은 더 큰 값(직전 오르막이면 그곳이 봉우리)에서 이어 오고, 누적 최솟값으로 전이를 O(1)에 한다
        # 시간 복잡도: O(n·(m + n)), m = max(nums)
        n = len(nums)
        if n < 3:
            return -1

        limit = max(nums) + n  # 최적해의 값은 어떤 원소에서 1씩 오르내린 값이라 이 범위를 넘지 않는다
        rising = [inf] + [abs(nums[0] - value) for value in range(1, limit + 1)]
        falling = [inf] * (limit + 1)
        for i in range(1, n):
            new_rising = [inf] * (limit + 1)
            best_below = inf
            for value in range(1, limit + 1):
                new_rising[value] = best_below + abs(nums[i] - value)
                best_below = min(best_below, rising[value])

            new_falling = [inf] * (limit + 1)
            best_above = inf
            for value in range(limit, 0, -1):
                new_falling[value] = best_above + abs(nums[i] - value)
                best_above = min(best_above, falling[value])
                if i >= 2:  # 봉우리는 인덱스 0이 될 수 없으므로 i - 1이 1 이상일 때만 오르막에서 내리막으로 넘어간다
                    best_above = min(best_above, rising[value])

            rising, falling = new_rising, new_falling
        return min(falling)
