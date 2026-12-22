class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        # 25%를 넘게 나오는 수는 4등분 지점 중 한 곳에 반드시 걸치므로, 그 지점의 값들만 이분 탐색으로 개수를 확인한다
        # 시간 복잡도: O(log n)
        n = len(arr)
        for candidate in (arr[n // 4], arr[n // 2], arr[3 * n // 4]):
            if bisect_right(arr, candidate) - bisect_left(arr, candidate) > n / 4:
                return candidate
