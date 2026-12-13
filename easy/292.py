class Solution:
    def canWinNim(self, n: int) -> bool:
        # 4의 배수 개가 남은 차례는 무엇을 가져가도 상대가 다시 4의 배수로 맞추므로 지고, 나머지는 4의 배수를 넘겨 이긴다
        # 시간 복잡도: O(1)
        return n % 4 != 0
