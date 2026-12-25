class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        # 어떤 비트가 한 원소에라도 켜져 있으면 전체 부분집합의 정확히 절반에서 그 비트가 XOR 결과에 남는다. 그래서 모든 원소를 OR한 값에 2^(n - 1)을 곱한다
        # 시간 복잡도: O(n)
        combined = 0
        for num in nums:
            combined |= num
        return combined << (len(nums) - 1)
