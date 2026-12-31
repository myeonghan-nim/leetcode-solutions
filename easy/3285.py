class Solution:
    def stableMountains(self, height: List[int], threshold: int) -> List[int]:
        # 바로 앞 산의 높이가 threshold보다 큰 산의 인덱스를 모은다. 0번 산은 앞 산이 없으므로 1번부터 본다
        # 시간 복잡도: O(n)
        return [i for i in range(1, len(height)) if height[i - 1] > threshold]
