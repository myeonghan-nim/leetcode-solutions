class Solution:
    def addedInteger(self, nums1: List[int], nums2: List[int]) -> int:
        # 모든 원소에 같은 수를 더하면 최솟값도 그만큼 옮겨지므로, 두 배열의 최솟값의 차이가 더한 수다
        # 시간 복잡도: O(n)
        return min(nums2) - min(nums1)
