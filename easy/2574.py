class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        # 왼쪽 합을 늘려 가며, 오른쪽 합은 전체 합에서 왼쪽 합과 자기 자신을 빼서 구한다
        # 시간 복잡도: O(n)
        total = sum(nums)
        result = []
        left_sum = 0
        for num in nums:
            result.append(abs(left_sum - (total - left_sum - num)))
            left_sum += num
        return result
