class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # 두 배열을 집합으로 바꿔 교집합을 구하면 중복이 저절로 빠진다
        # 시간 복잡도: O(n + m)
        return list(set(nums1) & set(nums2))
