from datetime import date


class Solution:
    def daysBetweenDates(self, date1: str, date2: str) -> int:
        # 두 문자열을 표준 라이브러리의 date로 바꿔 빼면 날짜 차이가 나오므로 그 절댓값을 돌려준다
        # 시간 복잡도: O(1)
        return abs((date.fromisoformat(date1) - date.fromisoformat(date2)).days)
