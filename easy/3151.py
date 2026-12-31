class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        # 이웃한 두 수의 홀짝이 다르면 두 나머지가 다르다. 모든 이웃 쌍에서 그런지 확인한다
        # 시간 복잡도: O(n)
        return all(left % 2 != right % 2 for left, right in zip(nums, nums[1:]))
