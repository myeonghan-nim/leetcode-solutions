class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        # arr[i] 앞에서 빠진 수는 arr[i] - i - 1개이므로, 빠진 수가 k개 이상이 되는 첫 위치 i를 이분 탐색으로 찾으면 답은 i + k다
        # 시간 복잡도: O(log n)
        left, right = 0, len(arr)
        while left < right:
            mid = (left + right) // 2
            if arr[mid] - mid - 1 < k:
                left = mid + 1
            else:
                right = mid
        return left + k
