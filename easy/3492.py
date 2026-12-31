class Solution:
    def maxContainers(self, n: int, w: int, maxWeight: int) -> int:
        # 칸의 수와 무게 제한으로 실을 수 있는 수 중 작은 쪽이 답이다
        # 시간 복잡도: O(1)
        return min(n * n, maxWeight // w)
