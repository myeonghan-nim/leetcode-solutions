class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        # 1부터 n까지의 집합에서 nums에 나온 값을 빼면 나오지 않은 값만 남는다
        # 시간 복잡도: O(n)
        return list(set(range(1, len(nums) + 1)) - set(nums))
