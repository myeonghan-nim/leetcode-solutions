class Solution:
    def largestSumAfterKNegations(self, nums: List[int], k: int) -> int:
        # 작은 음수부터 뒤집어 합을 키우고, 그래도 k가 홀수로 남으면 절댓값이 가장 작은 수 하나를 음수로 만든다
        # 시간 복잡도: O(n log n)
        nums.sort()
        for i in range(len(nums)):
            if k == 0 or nums[i] >= 0:
                break
            nums[i] = -nums[i]
            k -= 1
        total = sum(nums)
        if k % 2:
            total -= 2 * min(nums)  # 남은 횟수가 짝수면 같은 수를 두 번 뒤집어 원래대로 돌릴 수 있다
        return total
