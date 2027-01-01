class Solution:
    def minRotations(self, s: str) -> int:
        # 처음 위치인 0을 앞에 붙이고, 이웃한 두 숫자마다 바로 가는 거리와 반대로 도는 거리 중 짧은 쪽을 더한다
        # 시간 복잡도: O(n)
        total = 0
        for a, b in zip("0" + s, s):
            distance = abs(int(a) - int(b))
            total += min(distance, 10 - distance)
        return total
