class Solution:
    def busyStudent(self, startTime: list[int], endTime: list[int], queryTime: int) -> int:
        # 시작 시각과 종료 시각 사이에 queryTime이 들어 있는 학생을 센다
        # 시간 복잡도: O(n)
        return sum(start <= queryTime <= end for start, end in zip(startTime, endTime))
