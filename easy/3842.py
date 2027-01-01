class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        # 홀수 번 누른 전구만 마지막에 켜져 있으므로, 번호별 횟수를 세어 홀수인 것만 정렬한다
        # 시간 복잡도: O(n log n)
        return sorted(bulb for bulb, count in Counter(bulbs).items() if count % 2)
