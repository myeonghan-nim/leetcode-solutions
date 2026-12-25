class Solution:
    def getMaximumGenerated(self, n: int) -> int:
        # 규칙대로 배열을 앞에서부터 채운다. 짝수 자리는 절반 자리의 값이고, 홀수 자리는 절반 자리와 그 다음 자리의 합이다
        # 시간 복잡도: O(n)
        if n == 0:
            return 0
        nums = [0, 1] + [0] * (n - 1)
        for i in range(2, n + 1):
            nums[i] = nums[i // 2] if i % 2 == 0 else nums[i // 2] + nums[i // 2 + 1]
        return max(nums)
