class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        # 정렬하면 차이가 최소인 쌍은 반드시 이웃한 두 수이므로, 이웃 차이의 최솟값을 구한 뒤 그 차이를 가진 이웃 쌍만 모은다
        # 시간 복잡도: O(n log n)
        arr.sort()
        min_diff = min(b - a for a, b in zip(arr, arr[1:]))
        return [[a, b] for a, b in zip(arr, arr[1:]) if b - a == min_diff]
