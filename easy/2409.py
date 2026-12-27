class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        # 둘이 함께 있는 기간은 늦은 도착일부터 이른 출발일까지다. 두 날짜를 그해의 몇 번째 날인지로 바꿔 날 수를 센다. "MM-DD" 형식은 문자열 그대로 비교해도 날짜 순서와 같다
        # 시간 복잡도: O(1)
        days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

        def day_of_year(date: str) -> int:
            month, day = int(date[:2]), int(date[3:])
            return sum(days_in_month[: month - 1]) + day

        start = day_of_year(max(arriveAlice, arriveBob))
        end = day_of_year(min(leaveAlice, leaveBob))
        return max(0, end - start + 1)
