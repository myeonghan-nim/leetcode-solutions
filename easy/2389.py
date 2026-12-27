class Solution:
    def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        # 작은 수부터 고를수록 많이 고를 수 있으므로, 정렬한 뒤 nums를 누적 합으로 바꿔 두고 질의마다 질의 값 이하인 누적 합의 개수를 이분 탐색으로 찾는다
        # 시간 복잡도: O((n + m) log n)
        nums.sort()
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
        return [bisect_right(nums, query) for query in queries]
