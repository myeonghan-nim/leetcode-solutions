class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        # 두 배열을 집합으로 바꿔 서로의 차집합을 구한다
        # 시간 복잡도: O(n + m)
        set1, set2 = set(nums1), set(nums2)
        return [list(set1 - set2), list(set2 - set1)]
