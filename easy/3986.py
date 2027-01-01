class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        # 두 시각을 자정부터 지난 초로 바꾸어 뺀다
        # 시간 복잡도: O(1)
        def to_seconds(time: str) -> int:
            hours, minutes, seconds = map(int, time.split(":"))
            return hours * 3600 + minutes * 60 + seconds

        return to_seconds(endTime) - to_seconds(startTime)
