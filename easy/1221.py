class Solution:
    def balancedStringSplit(self, s: str) -> int:
        # R은 +1, L은 -1로 누적하다가 합이 0이 되는 순간마다 끊으면 조각 수가 가장 많아진다
        # 시간 복잡도: O(n)
        balance = 0
        pieces = 0
        for char in s:
            balance += 1 if char == "R" else -1
            if balance == 0:
                pieces += 1
        return pieces
