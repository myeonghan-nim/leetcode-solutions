class Solution:
    def numberOfChild(self, n: int, k: int) -> int:
        # 공은 n-1초마다 한쪽 끝에 닿아 방향을 바꾼다. 끝에 닿은 횟수가 짝수면 왼쪽 끝에서, 홀수면 오른쪽 끝에서 남은 시간만큼 움직인다
        # 시간 복잡도: O(1)
        turns, steps = divmod(k, n - 1)
        return steps if turns % 2 == 0 else n - 1 - steps
