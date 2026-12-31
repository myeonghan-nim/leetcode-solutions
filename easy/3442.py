class Solution:
    def maxDifference(self, s: str) -> int:
        # 차이를 가장 크게 하려면 홀수인 횟수 중 가장 큰 값에서 짝수인 횟수 중 가장 작은 값을 뺀다
        # 시간 복잡도: O(n)
        counts = Counter(s).values()
        return max(count for count in counts if count % 2) - min(count for count in counts if count % 2 == 0)
