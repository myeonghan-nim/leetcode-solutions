class Solution:
    def smallestRangeI(self, nums: List[int], k: int) -> int:
        # 최댓값은 k만큼 내리고 최솟값은 k만큼 올려 차이를 2k까지 줄일 수 있으며, 0보다 작아질 수는 없다
        # 시간 복잡도: O(n)
        return max(0, max(nums) - min(nums) - 2 * k)
