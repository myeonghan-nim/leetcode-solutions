class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        # 높은 자리일수록 값에 크게 영향을 주므로, 높은 자리부터 남은 합에서 9까지 최대한 채운다. n자리를 모두 9로 채워도 모자라면 만들 수 없다
        # 시간 복잡도: O(n)
        if s > 9 * n:
            return -1
        number = 0
        for _ in range(n):
            digit = min(9, s)
            number = number * 10 + digit
            s -= digit
        return number
