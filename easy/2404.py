class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        # 짝수만 세고, 횟수가 가장 많으면서 그중 값이 가장 작은 것이 이기도록 (횟수, -값) 쌍이 가장 큰 수를 고른다. 짝수가 없으면 max의 기본값인 -1을 돌려준다
        # 시간 복잡도: O(n)
        counts = Counter(num for num in nums if num % 2 == 0)
        return max(counts, key=lambda num: (counts[num], -num), default=-1)
