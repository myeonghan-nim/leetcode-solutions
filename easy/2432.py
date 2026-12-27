class Solution:
    def hardestWorker(self, n: int, logs: List[List[int]]) -> int:
        # 작업 시간은 끝난 시각에서 직전 작업이 끝난 시각을 뺀 값이다. 시간이 같으면 id가 작은 쪽이 이기도록 (시간, -id) 쌍이 가장 큰 것을 고른다. m은 logs의 길이다
        # 시간 복잡도: O(m)
        best = (0, 0)
        prev_time = 0
        for employee_id, leave_time in logs:
            best = max(best, (leave_time - prev_time, -employee_id))
            prev_time = leave_time
        return -best[1]
