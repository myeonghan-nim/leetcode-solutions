class Solution:
    def countIntersectingIntervals(self, intervals: List[List[int]]) -> int:
        # 겹치지 않는 쌍은 한쪽이 다른 쪽의 시작보다 먼저 끝난다. 전체 쌍의 수에서, 구간마다 그 시작보다 먼저 끝나는 구간의 수를 이분 탐색으로 구해 뺀다
        # 시간 복잡도: O(n log n)
        n = len(intervals)
        ends = sorted(end for _, end in intervals)
        return n * (n - 1) // 2 - sum(bisect_left(ends, start) for start, _ in intervals)
