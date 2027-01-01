class Solution:
    def minDeletions(self, nums: List[int]) -> int:
        # XOR이 0이라는 것은 두 수가 같다는 뜻이다. 같은 수가 이어진 묶음마다 하나만 남기면 되므로, 이웃한 두 수가 같은 곳의 수가 답이다
        # 시간 복잡도: O(n)
        return sum(a == b for a, b in zip(nums, nums[1:]))
