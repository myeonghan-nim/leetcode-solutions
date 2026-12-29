class Solution:
    def findKOr(self, nums: List[int], k: int) -> int:
        # 비트 자리마다 그 자리가 1인 수를 세고, k개 이상이면 답의 그 자리를 1로 만든다. 수가 2^31보다 작으므로 31자리만 본다. b는 비트 수다
        # 시간 복잡도: O(n·b)
        result = 0
        for bit in range(31):
            if sum(num >> bit & 1 for num in nums) >= k:
                result |= 1 << bit
        return result
