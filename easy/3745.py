class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        # 가장 큰 두 수를 더하고 가장 작은 수를 뺀다. 원소가 셋 이상이라 세 수의 자리는 겹치지 않는다
        # 시간 복잡도: O(n)
        return sum(nlargest(2, nums)) - min(nums)
