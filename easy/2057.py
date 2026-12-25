class Solution:
    def smallestEqual(self, nums: List[int]) -> int:
        # 앞에서부터 보면서 인덱스를 10으로 나눈 나머지가 값과 같은 첫 인덱스를 돌려준다
        # 시간 복잡도: O(n)
        for i, num in enumerate(nums):
            if i % 10 == num:
                return i
        return -1
