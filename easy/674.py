class Solution:
    def findLengthOfLCIS(self, nums: List[int]) -> int:
        # 앞 수보다 크면 지금 이어지는 증가 구간의 길이를 늘리고, 아니면 1로 되돌리며 최댓값을 기록한다
        # 시간 복잡도: O(n)
        best = length = 1
        for i in range(1, len(nums)):
            length = length + 1 if nums[i] > nums[i - 1] else 1
            best = max(best, length)
        return best
