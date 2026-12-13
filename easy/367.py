class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        # 1부터 num 사이에서 제곱이 num인 정수를 이분 탐색으로 찾는다
        # 시간 복잡도: O(log num)
        lo, hi = 1, num
        while lo <= hi:
            mid = (lo + hi) // 2
            square = mid * mid
            if square == num:
                return True
            if square < num:
                lo = mid + 1
            else:
                hi = mid - 1
        return False
