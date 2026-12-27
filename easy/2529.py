class Solution:
    def maximumCount(self, nums: List[int]) -> int:
        # 정렬되어 있으므로 이분 탐색으로 0이 들어갈 가장 왼쪽 자리와 가장 오른쪽 자리를 찾으면, 왼쪽 자리의 앞이 모두 음수이고 오른쪽 자리부터가 모두 양수다
        # 시간 복잡도: O(log n)
        negatives = bisect_left(nums, 0)
        positives = len(nums) - bisect_right(nums, 0)
        return max(negatives, positives)
