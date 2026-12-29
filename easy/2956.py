class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # 두 배열을 집합으로 바꿔 두고, 각 배열에서 상대 집합에 들어 있는 원소의 수를 센다
        # 시간 복잡도: O(n + m)
        set1, set2 = set(nums1), set(nums2)
        return [sum(num in set2 for num in nums1), sum(num in set1 for num in nums2)]
