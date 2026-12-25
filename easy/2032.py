class Solution:
    def twoOutOfThree(self, nums1: List[int], nums2: List[int], nums3: List[int]) -> List[int]:
        # 배열마다 중복을 없앤 뒤 값이 몇 개의 배열에 나왔는지 세어, 두 곳 이상에 나온 값만 남긴다. n은 세 배열 길이의 합이다
        # 시간 복잡도: O(n)
        array_counts = Counter()
        for nums in (nums1, nums2, nums3):
            array_counts.update(set(nums))
        return [num for num, count in array_counts.items() if count >= 2]
