class Solution:
    def maxSubsequence(self, nums: List[int], k: int) -> List[int]:
        # 값이 큰 순으로 인덱스 k개를 고른 뒤, 원래 순서가 유지되도록 인덱스를 오름차순으로 다시 정렬해 값을 꺼낸다
        # 시간 복잡도: O(n log k)
        indices = nlargest(k, range(len(nums)), key=lambda i: nums[i])
        return [nums[i] for i in sorted(indices)]
