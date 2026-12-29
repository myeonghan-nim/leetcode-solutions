class Solution:
    def findChampion(self, grid: List[List[int]]) -> int:
        # 지금까지의 우승 후보보다 강한 팀이 나오면 후보를 바꾼다. 강함이 이어지므로(a > b, b > c이면 a > c) 마지막 후보는 앞서 밀려난 팀 모두보다 강하다
        # 시간 복잡도: O(n)
        champion = 0
        for team in range(1, len(grid)):
            if grid[team][champion]:
                champion = team
        return champion
