class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        # 값마다 나온 횟수를 세고, 그 횟수가 최댓값과 같은 값들의 횟수를 모두 더한다
        # 시간 복잡도: O(n)
        counts = Counter(nums).values()
        highest = max(counts)
        return sum(count for count in counts if count == highest)
