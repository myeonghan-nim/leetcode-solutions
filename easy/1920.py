class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:
        # 각 값을 다시 인덱스로 써서 nums[nums[i]]를 차례로 모은다
        # 시간 복잡도: O(n)
        return [nums[num] for num in nums]
