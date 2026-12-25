class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # 같은 배열을 두 번 이어 붙인다
        # 시간 복잡도: O(n)
        return nums + nums
