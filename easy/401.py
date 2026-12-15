class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        # 가능한 시각은 12 * 60개뿐이므로 모두 훑으며, 시와 분의 켜진 비트 수 합이 turnedOn과 같은 시각만 고른다
        # 시간 복잡도: O(1)
        return [f"{hour}:{minute:02d}" for hour in range(12) for minute in range(60) if hour.bit_count() + minute.bit_count() == turnedOn]
