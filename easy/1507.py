class Solution:
    def reformatDate(self, date: str) -> str:
        # 날짜를 세 조각으로 나눠 일은 뒤의 두 글자를 떼고, 월은 이름의 순번으로 바꿔 둘 다 두 자리로 맞춘다
        # 시간 복잡도: O(1)
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        day, month, year = date.split()
        return f"{year}-{months.index(month) + 1:02}-{int(day[:-2]):02}"
