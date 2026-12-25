class Solution:
    def countBalls(self, lowLimit: int, highLimit: int) -> int:
        # 공 번호의 자릿수 합이 상자 번호이므로, 자릿수 합별로 공의 수를 세어 가장 큰 값을 고른다. n은 공의 수다
        # 시간 복잡도: O(n log highLimit)
        box_counts = Counter(sum(map(int, str(ball))) for ball in range(lowLimit, highLimit + 1))
        return max(box_counts.values())
