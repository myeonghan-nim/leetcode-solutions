class Solution:
    def hasValidPath(self, grid: List[List[str]]) -> bool:
        # dp[c]의 b번째 비트 = 그 칸까지 열린 괄호가 b개 남는 경로가 있음. '('는 왼쪽, ')'는 오른쪽 시프트이며 0에서 닫으면 비트가 밀려 사라진다. 남은 칸으로 다 닫을 수 없는 비트는 잘라 내고, 짧은 변을 열로 삼는다
        # 시간 복잡도: O(m·n·(m + n) / w) (w는 워드 크기)
        m, n = len(grid), len(grid[0])
        length = m + n - 1

        if length % 2 == 1 or grid[0][0] == ")" or grid[-1][-1] == "(":
            return False

        transposed = m < n
        rows, cols = (n, m) if transposed else (m, n)

        dp = [0] * cols
        dp[0] = 1
        for r in range(rows):
            for c in range(cols):
                states = dp[c]
                if c > 0:
                    states |= dp[c - 1]

                char = grid[c][r] if transposed else grid[r][c]
                if char == "(":
                    states <<= 1
                else:
                    states >>= 1

                remaining = rows + cols - 2 - r - c
                dp[c] = states & ((1 << (remaining + 1)) - 1)

        return bool(dp[-1] & 1)
