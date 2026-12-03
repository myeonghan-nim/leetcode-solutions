class Solution:
    def maxDifference(self, nums: List[int]) -> int:
        # 뒤에서부터 DP. diff[i] = nums[i:]가 남았을 때 지금 둘 사람이 만들 수 있는 (자기 점수 - 상대 점수)의 최댓값. 가져간 합이 3의 배수가 아니면 차례가 유지되어 남은 판의 값을 더하고, 3의 배수면 상대 차례가 되어 뺀다
        # 시간 복잡도: O(n)
        n = len(nums)
        diff = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            one = nums[i]
            diff[i] = one + (diff[i + 1] if one % 3 else -diff[i + 1])
            if i + 1 < n:
                two = one + nums[i + 1]
                diff[i] = max(diff[i], two + (diff[i + 2] if two % 3 else -diff[i + 2]))
        return diff[0]
