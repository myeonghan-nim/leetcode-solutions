class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        # 모두 양수라 많이, 그리고 큰 수부터 고를수록 합이 커진다. 집합으로 중복을 없앤 뒤 큰 순서로 k개를 고른다
        # 시간 복잡도: O(n log k)
        return nlargest(k, set(nums))
