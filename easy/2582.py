class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        # 끝에서 끝까지 가는 데 n - 1초가 걸린다. 끝까지 간 횟수가 짝수면 앞에서 뒤로, 홀수면 뒤에서 앞으로 가는 중이고, 나머지가 그 방향으로 움직인 칸 수다
        # 시간 복잡도: O(1)
        rounds, steps = divmod(time, n - 1)
        return 1 + steps if rounds % 2 == 0 else n - steps
