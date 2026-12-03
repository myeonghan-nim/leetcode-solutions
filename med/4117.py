class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        # 양수끼리는 더할수록 커지기만 하므로 연산은 많아야 한 번만 쓴다. 가장 큰 수를 나머지 둘의 합으로 바꾸면 범위가 (작은 수 + 중간 수) - 작은 수 = 중간 수가 되므로, 그대로 둘 때의 범위와 비교한다
        # 시간 복잡도: O(1)
        low, middle, high = sorted((a, b, c))
        return min(high - low, middle)
