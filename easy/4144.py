class Solution:
    def extremumRatioSum(self, nums: List[int]) -> float:
        # 시작점을 정하고 끝점을 한 칸씩 늘리며 최댓값과 최솟값을 갱신하면, 부분 배열마다 비율을 바로 구할 수 있다
        # 시간 복잡도: O(n²)
        total = 0
        for start in range(len(nums)):
            max_value = min_value = nums[start]
            for num in nums[start:]:
                max_value = max(max_value, num)
                min_value = min(min_value, num)
                total += max_value / min_value
        return total
