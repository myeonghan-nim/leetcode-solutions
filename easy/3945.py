class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        # 숫자마다 (숫자 * 나온 횟수)를 더한 값은 모든 자릿수를 그냥 더한 값과 같다
        # 시간 복잡도: O(log n)
        return sum(map(int, str(n)))
