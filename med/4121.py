class Solution:
    def minCost(self, nums: List[int]) -> int:
        # 최종값과 다른 값을 쓰는 연산은 비용만 든다. 그래서 같은 값이 이어진 구간 하나를 남기고 그 왼쪽은 구간 첫 칸의 접두 연산 한 번, 오른쪽은 구간 끝 칸의 접미 연산 한 번으로 덮는 방법만 비교하면 된다
        # 시간 복잡도: O(n)
        n = len(nums)
        costs = []
        start = 0
        while start < n:
            end = start
            while end + 1 < n and nums[end + 1] == nums[start]:
                end += 1
            if start != n - 1 and end != 0:  # 맨 앞이나 맨 끝 한 칸뿐인 구간은 연산 인덱스(0 < i < n - 1)로 고를 수 없다
                costs.append((start + n - 1 - end) * nums[start])
            start = end + 1
        return min(costs)
