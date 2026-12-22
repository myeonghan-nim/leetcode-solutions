class Solution:
    def isPathCrossing(self, path: str) -> bool:
        # 지나간 좌표를 집합에 담아 두고, 한 칸 움직일 때마다 이미 들른 좌표인지 확인한다
        # 시간 복잡도: O(n)
        moves = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}
        x = y = 0
        visited = {(0, 0)}
        for direction in path:
            dx, dy = moves[direction]
            x, y = x + dx, y + dy
            if (x, y) in visited:
                return True
            visited.add((x, y))
        return False
