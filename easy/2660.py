class Solution:
    def isWinner(self, player1: List[int], player2: List[int]) -> int:
        # 선수마다 점수를 따로 계산한다. 바로 앞 두 차례 중에 핀 10개를 모두 쓰러뜨린 적이 있으면 그 차례의 값을 두 배로 더한다
        # 시간 복잡도: O(n)
        def score(pins: List[int]) -> int:
            total = 0
            for i, pin in enumerate(pins):
                doubled = (i >= 1 and pins[i - 1] == 10) or (i >= 2 and pins[i - 2] == 10)
                total += 2 * pin if doubled else pin
            return total

        score1, score2 = score(player1), score(player2)
        if score1 > score2:
            return 1
        return 2 if score2 > score1 else 0
