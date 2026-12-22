class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        # 나온 횟수가 적은 순으로, 횟수가 같으면 값이 큰 순으로 정렬한다
        # 시간 복잡도: O(n log n)
        counts = Counter(nums)
        return sorted(nums, key=lambda num: (counts[num], -num))
