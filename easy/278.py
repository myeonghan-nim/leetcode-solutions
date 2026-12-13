class Solution:
    def firstBadVersion(self, n: int) -> int:
        # 이분 탐색으로 범위를 좁히되, 나쁜 버전을 만나면 그 버전을 후보로 남기려고 hi를 mid로 둔다
        # 시간 복잡도: O(log n)
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
