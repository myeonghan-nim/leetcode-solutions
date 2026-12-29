class Solution:
    def minNumber(self, nums1: List[int], nums2: List[int]) -> int:
        # 두 배열에 함께 있는 숫자가 있으면 그중 가장 작은 한 자리 수가 답이다. 없으면 각 배열의 최솟값 둘 중 작은 쪽을 십의 자리에 놓는다
        # 시간 복잡도: O(n + m)
        common = set(nums1) & set(nums2)
        if common:
            return min(common)
        smallest1, smallest2 = min(nums1), min(nums2)
        return min(smallest1, smallest2) * 10 + max(smallest1, smallest2)
