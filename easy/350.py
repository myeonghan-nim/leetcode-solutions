class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Counter의 & 연산은 원소마다 두 개수 중 작은 쪽을 남기므로, 그대로 펼치면 겹치는 횟수만큼의 교집합이 된다
        # 시간 복잡도: O(n + m)
        return list((Counter(nums1) & Counter(nums2)).elements())
