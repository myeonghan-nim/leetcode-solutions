class Solution:
    def canAliceWin(self, n: int) -> bool:
        # 10개부터 시작해 차례마다 하나씩 줄어드는 개수를 번갈아 가져가고, 가져갈 만큼 남지 않은 사람이 진다. 가져간 횟수가 홀수면 Alice가 이긴다
        # 시간 복잡도: O(1)
        alice_wins = False

        for stones in range(10, 0, -1):
            if n < stones:
                break

            n -= stones
            alice_wins = not alice_wins

        return alice_wins
