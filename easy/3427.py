class Solution:
    def subarraySum(self, nums: List[int]) -> int:
        # 누적 합을 쌓아 가며, 인덱스마다 구간의 합을 두 누적 합의 차로 바로 구해 더한다
        # 시간 복잡도: O(n)
        prefix = [0]
        total = 0
        for i, num in enumerate(nums):
            prefix.append(prefix[-1] + num)
            total += prefix[-1] - prefix[max(0, i - num)]
        return total
