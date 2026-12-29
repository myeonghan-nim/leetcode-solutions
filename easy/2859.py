class Solution:
    def sumIndicesWithKSetBits(self, nums: List[int], k: int) -> int:
        # bit_count()로 인덱스의 1인 비트 수를 세어, k개인 자리의 값만 더한다
        # 시간 복잡도: O(n)
        return sum(num for i, num in enumerate(nums) if i.bit_count() == k)
