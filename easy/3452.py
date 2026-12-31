class Solution:
    def sumOfGoodNumbers(self, nums: List[int], k: int) -> int:
        # 수마다 k칸 앞과 k칸 뒤의 수를 비교해, 있는 쪽보다 모두 크면 더한다
        # 시간 복잡도: O(n)
        total = 0
        for i, num in enumerate(nums):
            beats_left = i < k or num > nums[i - k]
            beats_right = i + k >= len(nums) or num > nums[i + k]
            if beats_left and beats_right:
                total += num
        return total
