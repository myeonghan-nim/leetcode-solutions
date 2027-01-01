class Solution:
    def maxProductPair(self, nums: List[int], target: int) -> List[int]:
        # 합이 정해져 있으면 두 수의 차이가 작을수록 곱이 크다. 그래서 짝이 있는 큰 쪽 수 중에서 가장 작은 것을 고른다
        # 시간 복잡도: O(n)
        index_of = {num: i for i, num in enumerate(nums)}
        larger = min((num for num in index_of if num > target - num and target - num in index_of), default=None)
        if larger is None:
            return [-1, -1]
        return [index_of[larger], index_of[target - larger]]
