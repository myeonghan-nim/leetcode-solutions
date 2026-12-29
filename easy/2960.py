class Solution:
    def countTestedDevices(self, batteryPercentages: List[int]) -> int:
        # 어떤 기기의 배터리는 앞에서 검사한 기기 수만큼 줄어 있으므로, 원래 값이 그 수보다 클 때만 검사할 수 있다
        # 시간 복잡도: O(n)
        tested = 0
        for battery in batteryPercentages:
            if battery > tested:
                tested += 1
        return tested
