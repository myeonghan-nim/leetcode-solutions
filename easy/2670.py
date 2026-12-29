class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        # 뒤에서부터 집합에 담아 가며 각 위치에서 시작하는 접미사의 서로 다른 원소 수를 적어 두고, 앞에서부터 같은 방법으로 접두사의 수를 세며 뺀다
        # 시간 복잡도: O(n)
        n = len(nums)
        suffix_distinct = [0] * (n + 1)
        seen = set()
        for i in range(n - 1, -1, -1):
            seen.add(nums[i])
            suffix_distinct[i] = len(seen)
        result = []
        seen.clear()
        for i, num in enumerate(nums):
            seen.add(num)
            result.append(len(seen) - suffix_distinct[i + 1])
        return result
