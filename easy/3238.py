class Solution:
    def winningPlayerCount(self, n: int, pick: List[List[int]]) -> int:
        # (사람, 색) 쌍마다 공의 개수를 센다. 여러 색으로 이긴 사람을 한 번만 세도록 이긴 사람은 집합에 모은다. p는 pick의 길이다
        # 시간 복잡도: O(p)
        counts = Counter((player, color) for player, color in pick)
        return len({player for (player, _), count in counts.items() if count > player})
