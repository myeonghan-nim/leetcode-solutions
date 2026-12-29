class Solution:
    def circularGameLosers(self, n: int, k: int) -> List[int]:
        # 규칙대로 공을 돌리며 받은 사람을 표시하고, 이미 받은 사람에게 공이 가면 멈춘다. 자리를 0부터 세면 나머지 연산으로 원을 돌 수 있다
        # 시간 복잡도: O(n)
        received = [False] * n
        position = 0
        turn = 1
        while not received[position]:
            received[position] = True
            position = (position + turn * k) % n
            turn += 1
        return [i + 1 for i in range(n) if not received[i]]
