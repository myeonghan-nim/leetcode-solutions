class Solution:
    def countCompleteDayPairs(self, hours: List[int]) -> int:
        # 두 수의 합이 24의 배수면 24로 나눈 나머지끼리 서로 채워 준다. 앞에서 나온 나머지의 개수를 세어 두고 짝이 되는 나머지의 개수를 더한다
        # 시간 복잡도: O(n)
        remainder_counts = [0] * 24
        pairs = 0
        for hour in hours:
            pairs += remainder_counts[-hour % 24]
            remainder_counts[hour % 24] += 1
        return pairs
