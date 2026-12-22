class Solution:
    def countOdds(self, low: int, high: int) -> int:
        # 0부터 x까지의 홀수는 (x + 1) // 2개이므로, high까지의 개수에서 low 앞까지의 개수를 뺀다
        # 시간 복잡도: O(1)
        return (high + 1) // 2 - low // 2
