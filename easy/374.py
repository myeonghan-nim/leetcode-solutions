class Solution:
    def guessNumber(self, n: int) -> int:
        # guess의 응답으로 정답이 mid보다 큰지 작은지 알 수 있으니 이분 탐색으로 범위를 절반씩 줄인다
        # 시간 복잡도: O(log n)
        lo, hi = 1, n
        while True:
            mid = (lo + hi) // 2
            result = guess(mid)
            if result == 0:
                return mid
            if result < 0:
                hi = mid - 1
            else:
                lo = mid + 1
