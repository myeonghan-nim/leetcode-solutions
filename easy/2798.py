class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
        # 일한 시간이 target 이상인 직원을 센다
        # 시간 복잡도: O(n)
        return sum(hour >= target for hour in hours)
