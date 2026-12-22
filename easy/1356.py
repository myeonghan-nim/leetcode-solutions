class Solution:
    def sortByBits(self, arr: list[int]) -> list[int]:
        # 1인 비트 수를 첫째 기준, 수 자체를 둘째 기준으로 삼아 정렬한다
        # 시간 복잡도: O(n log n)
        return sorted(arr, key=lambda num: (num.bit_count(), num))
