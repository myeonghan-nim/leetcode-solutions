class Solution:
    def findIndices(self, nums: List[int], indexDifference: int, valueDifference: int) -> List[int]:
        # j를 뒤로 옮기며, j에서 indexDifference 이상 떨어진 앞쪽 수들 중 최솟값과 최댓값의 위치만 기억한다. nums[j]와 가장 차이가 큰 수는 그 둘 중 하나다
        # 시간 복잡도: O(n)
        min_index = max_index = 0
        for j in range(indexDifference, len(nums)):
            i = j - indexDifference
            if nums[i] < nums[min_index]:
                min_index = i
            if nums[i] > nums[max_index]:
                max_index = i
            if nums[j] - nums[min_index] >= valueDifference:
                return [min_index, j]
            if nums[max_index] - nums[j] >= valueDifference:
                return [max_index, j]
        return [-1, -1]
