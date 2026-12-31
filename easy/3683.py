class Solution:
    def earliestTime(self, tasks: List[List[int]]) -> int:
        # 작업마다 끝나는 시각은 시작 시각에 걸리는 시간을 더한 값이다. 하나만 끝나면 되므로 그중 가장 이른 시각이 답이다
        # 시간 복잡도: O(n)
        return min(start + duration for start, duration in tasks)
