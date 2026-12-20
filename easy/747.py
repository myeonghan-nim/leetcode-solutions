class Solution:
    def dominantIndex(self, nums: List[int]) -> int:
        # 가장 큰 수가 나머지 모든 수의 두 배 이상이려면 두 번째로 큰 수의 두 배 이상이면 된다
        # 시간 복잡도: O(n)
        largest = max(nums)
        if all(largest >= 2 * num for num in nums if num != largest):
            return nums.index(largest)
        return -1
