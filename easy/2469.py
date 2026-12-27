class Solution:
    def convertTemperature(self, celsius: float) -> List[float]:
        # 문제에 주어진 두 식을 그대로 계산한다
        # 시간 복잡도: O(1)
        return [celsius + 273.15, celsius * 1.80 + 32.00]
