class Solution:
    def getMinDistance(self, nums: List[int], target: int, start: int) -> int:
        # 값이 target인 모든 인덱스에 대해 start와의 거리를 구하고 그중 가장 작은 값을 고른다
        # 시간 복잡도: O(n)
        return min(abs(i - start) for i, num in enumerate(nums) if num == target)
