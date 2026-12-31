class Solution:
    def winningPlayer(self, x: int, y: int) -> str:
        # 115를 만드는 방법은 75 하나와 10 네 개뿐이라 진행할 수 있는 차례의 수가 정해져 있다. 그 수가 홀수면 Alice가 마지막으로 가져간다
        # 시간 복잡도: O(1)
        turns = min(x, y // 4)
        return "Alice" if turns % 2 else "Bob"
