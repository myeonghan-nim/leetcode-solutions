class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        # 두 시각의 차이를 분으로 구한 뒤 큰 단위(60, 15, 5, 1분)부터 쓸 수 있는 만큼 쓴다. 큰 단위가 바로 아래 단위의 배수라 큰 것부터 쓰면 횟수가 가장 적다
        # 시간 복잡도: O(1)
        def to_minutes(time: str) -> int:
            return int(time[:2]) * 60 + int(time[3:])

        diff = to_minutes(correct) - to_minutes(current)
        operations = 0
        for step in (60, 15, 5, 1):
            operations += diff // step
            diff %= step
        return operations
