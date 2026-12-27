class Solution:
    def findFinalValue(self, nums: List[int], original: int) -> int:
        # nums를 집합에 담아 두고, original이 집합에 있는 동안 두 배로 늘린다
        # 시간 복잡도: O(n)
        seen = set(nums)
        while original in seen:
            original *= 2
        return original
