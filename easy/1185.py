from datetime import date


class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:
        # 표준 라이브러리의 date가 요일을 월요일 0부터 번호로 알려 주므로 그 번호로 요일 이름을 고른다
        # 시간 복잡도: O(1)
        day_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        return day_names[date(year, month, day).weekday()]
