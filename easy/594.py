class Solution:
    def findLHS(self, nums: List[int]) -> int:
        # 순서와 상관없이 값 x와 x + 1만 모으면 되므로, 값마다 개수를 세어 두 값이 모두 있을 때 개수 합의 최댓값을 구한다
        # 시간 복잡도: O(n)
        count = Counter(nums)
        return max((count[num] + count[num + 1] for num in count if num + 1 in count), default=0)
