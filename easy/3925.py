class Solution:
    def concatWithReverse(self, nums: List[int]) -> List[int]:
        # 원래 배열 뒤에 뒤집은 배열을 이어 붙인다
        # 시간 복잡도: O(n)
        return nums + nums[::-1]
