class Solution:
    def shortestToChar(self, s: str, c: str) -> List[int]:
        # 왼쪽에서 오른쪽으로 한 번, 오른쪽에서 왼쪽으로 한 번 훑으며 가장 가까운 c까지의 거리를 각각 구해 작은 값을 남긴다
        # 시간 복잡도: O(n)
        n = len(s)
        distances = [n] * n
        last = -n
        for i in range(n):
            if s[i] == c:
                last = i
            distances[i] = i - last
        last = 2 * n
        for i in range(n - 1, -1, -1):
            if s[i] == c:
                last = i
            distances[i] = min(distances[i], last - i)
        return distances
