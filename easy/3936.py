class Solution:
    def minimumSwaps(self, nums: List[int]) -> int:
        # 0이 아닌 수가 m개면 마지막에는 앞 m칸에 0이 없어야 한다. 앞 m칸에 있는 0마다 뒤쪽의 0이 아닌 수와 한 번씩 바꾸면 되므로 그 0의 수가 답이다
        # 시간 복잡도: O(n)
        nonzero_count = len(nums) - nums.count(0)
        return nums[:nonzero_count].count(0)
