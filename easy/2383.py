class Solution:
    def minNumberOfHours(self, initialEnergy: int, initialExperience: int, energy: List[int], experience: List[int]) -> int:
        # 에너지는 줄기만 하므로 상대 에너지의 합보다 1 많으면 된다. 경험은 상대를 만날 때마다 모자란 만큼(상대보다 1 많아지도록) 미리 훈련한 것으로 치고, 이긴 뒤 상대의 경험을 더한다
        # 시간 복잡도: O(n)
        hours = max(0, sum(energy) + 1 - initialEnergy)
        current = initialExperience
        for opponent in experience:
            if current <= opponent:
                hours += opponent + 1 - current
                current = opponent + 1
            current += opponent
        return hours
