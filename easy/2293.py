class Solution:
    def minMaxGame(self, nums: List[int]) -> int:
        # 둘씩 묶어 짝수 번째 묶음에서는 작은 값을, 홀수 번째 묶음에서는 큰 값을 남기기를 하나가 남을 때까지 되풀이한다. 길이가 매번 절반이 되므로 전체 작업량은 n에 비례한다
        # 시간 복잡도: O(n)
        while len(nums) > 1:
            nums = [max(nums[2 * i], nums[2 * i + 1]) if i % 2 else min(nums[2 * i], nums[2 * i + 1]) for i in range(len(nums) // 2)]
        return nums[0]
