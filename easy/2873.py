class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        # 각 수를 nums[k]로 보고, 그 앞에서 만들 수 있는 가장 큰 nums[i] - nums[j]와 곱한다. 그 차이는 앞에서 본 최댓값에서 지금 수를 빼며 갱신한다
        # 시간 복잡도: O(n)
        best = max_diff = max_num = 0
        for num in nums:
            best = max(best, max_diff * num)
            max_diff = max(max_diff, max_num - num)
            max_num = max(max_num, num)
        return best
