class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        # 본 수를 집합에 담아 두고, 이미 본 수가 다시 나올 때만 결과에 XOR한다
        # 시간 복잡도: O(n)
        seen = set()
        result = 0
        for num in nums:
            if num in seen:
                result ^= num
            seen.add(num)
        return result
