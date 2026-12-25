class Solution:
    def totalMoney(self, n: int) -> int:
        # 첫 주의 합은 28이고 주가 지날 때마다 7씩 늘어난다. 꽉 찬 주들의 합과 마지막 주에 남은 날들의 합을 등차수열 공식으로 구한다
        # 시간 복잡도: O(1)
        weeks, days = divmod(n, 7)
        full_weeks = 28 * weeks + 7 * weeks * (weeks - 1) // 2
        # 마지막 주는 월요일에 weeks + 1을 넣고 하루에 1씩 늘어난다
        last_week = days * (weeks + 1) + days * (days - 1) // 2
        return full_weeks + last_week
