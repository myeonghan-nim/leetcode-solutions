class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        # 수가 모두 다르므로, 앞의 세 수 가운데 중간값은 자기보다 작은 수와 큰 수가 하나씩 있어 전체의 최솟값도 최댓값도 아니다
        # 시간 복잡도: O(1)
        if len(nums) < 3:
            return -1
        return sorted(nums[:3])[1]
