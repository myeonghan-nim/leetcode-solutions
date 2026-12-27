class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        # nums를 집합에 담아 두고, 부호를 바꾼 값도 집합에 있는 양수 중 가장 큰 것을 고른다. 없으면 max의 기본값인 -1을 돌려준다
        # 시간 복잡도: O(n)
        seen = set(nums)
        return max((num for num in seen if num > 0 and -num in seen), default=-1)
