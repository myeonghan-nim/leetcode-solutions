class Solution:
    def evenNumberBitwiseORs(self, nums: List[int]) -> int:
        # 0에서 시작해 짝수만 골라 차례로 OR한다. 짝수가 하나도 없으면 0이 그대로 남는다
        # 시간 복잡도: O(n)
        result = 0
        for num in nums:
            if num % 2 == 0:
                result |= num
        return result
