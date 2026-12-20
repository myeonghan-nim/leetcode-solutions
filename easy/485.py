class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # 1이 이어지는 동안 길이를 늘리고 0을 만나면 0으로 되돌리며, 그동안의 최대 길이를 기록한다
        # 시간 복잡도: O(n)
        longest = current = 0
        for num in nums:
            current = current + 1 if num else 0
            longest = max(longest, current)
        return longest
