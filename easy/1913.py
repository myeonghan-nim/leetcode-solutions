class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        # 모든 값이 양수이므로 가장 큰 두 수의 곱에서 가장 작은 두 수의 곱을 빼면 차이가 최대가 된다
        # 시간 복잡도: O(n)
        largest = nlargest(2, nums)
        smallest = nsmallest(2, nums)
        return largest[0] * largest[1] - smallest[0] * smallest[1]
