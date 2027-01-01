class Solution:
    def isMiddleElementUnique(self, nums: List[int]) -> bool:
        # 가운데 원소가 배열에 몇 번 나오는지 세어 한 번뿐인지 확인한다
        # 시간 복잡도: O(n)
        return nums.count(nums[len(nums) // 2]) == 1
