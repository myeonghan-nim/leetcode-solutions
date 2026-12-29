class Solution:
    def findPeaks(self, mountain: List[int]) -> List[int]:
        # 양 끝을 뺀 자리 가운데 양옆보다 큰 자리를 모은다
        # 시간 복잡도: O(n)
        return [i for i in range(1, len(mountain) - 1) if mountain[i - 1] < mountain[i] > mountain[i + 1]]
