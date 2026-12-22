class Solution:
    def dayOfYear(self, date: str) -> int:
        # 앞선 달들의 일수를 모두 더한 뒤 일을 더한다. 윤년이면 2월을 29일로 센다
        # 시간 복잡도: O(1)
        year, month, day = map(int, date.split("-"))
        days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
            days_in_month[1] = 29
        return sum(days_in_month[: month - 1]) + day
