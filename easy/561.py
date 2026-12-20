class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        # 정렬한 뒤 이웃한 두 수끼리 짝지으면 각 쌍에서 버려지는 큰 값이 가장 작아지므로, 짝수 인덱스(0, 2, 4, ...) 값의 합이 답이다
        # 시간 복잡도: O(n log n)
        return sum(sorted(nums)[::2])
