class Solution:
    def average(self, salary: list[int]) -> float:
        # 전체 합에서 최솟값과 최댓값을 빼고 남은 인원수로 나눈다
        # 시간 복잡도: O(n)
        return (sum(salary) - min(salary) - max(salary)) / (len(salary) - 2)
