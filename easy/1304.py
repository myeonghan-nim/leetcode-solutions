class Solution:
    def sumZero(self, n: int) -> list[int]:
        # 1 - n부터 2씩 늘린 n개의 수는 0을 가운데 두고 대칭이라 서로 다르면서 합이 0이다
        # 시간 복잡도: O(n)
        return list(range(1 - n, n, 2))
