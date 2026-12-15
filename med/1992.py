class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        # 그룹은 직사각형이라 위쪽과 왼쪽이 숲(또는 경계)인 칸이 곧 왼쪽 위 꼭짓점이다. 그 칸에서 아래와 오른쪽으로 농지가 끝날 때까지 늘려 오른쪽 아래 꼭짓점을 찾는다
        # 시간 복잡도: O(m·n)
        m, n = len(land), len(land[0])
        groups = []
        for r1 in range(m):
            for c1 in range(n):
                if not land[r1][c1] or (r1 and land[r1 - 1][c1]) or (c1 and land[r1][c1 - 1]):
                    continue
                r2, c2 = r1, c1
                while r2 + 1 < m and land[r2 + 1][c1]:
                    r2 += 1
                while c2 + 1 < n and land[r1][c2 + 1]:
                    c2 += 1
                groups.append([r1, c1, r2, c2])
        return groups
