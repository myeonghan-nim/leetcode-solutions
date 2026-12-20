class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        # 수마다 등장 횟수와 처음, 마지막 위치를 기록하고, 등장 횟수가 차수와 같은 수 가운데 처음부터 마지막까지가 가장 짧은 길이를 고른다
        # 시간 복잡도: O(n)
        first, last, count = {}, {}, Counter(nums)
        for index, num in enumerate(nums):
            first.setdefault(num, index)
            last[num] = index
        degree = max(count.values())
        return min(last[num] - first[num] + 1 for num in count if count[num] == degree)
