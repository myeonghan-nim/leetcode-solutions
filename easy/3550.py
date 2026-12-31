class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        # 앞에서부터 자릿수의 합이 인덱스와 같은지 확인하므로, 처음 찾은 것이 가장 작은 인덱스다. M은 배열의 최댓값이다
        # 시간 복잡도: O(n log M)
        for i, num in enumerate(nums):
            if sum(map(int, str(num))) == i:
                return i
        return -1
