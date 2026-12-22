class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        # arr2를 정렬해 두고, arr1의 수마다 num - d 이상인 첫 수를 이분 탐색으로 찾아 그 수가 num + d를 넘으면 가까운 수가 없는 것이다
        # 시간 복잡도: O((n + m) log m)
        arr2.sort()
        count = 0
        for num in arr1:
            i = bisect_left(arr2, num - d)
            if i == len(arr2) or arr2[i] > num + d:
                count += 1
        return count
