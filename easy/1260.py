class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        # 격자를 한 줄로 펴면 한 번의 이동은 오른쪽으로 한 칸 회전이므로, k칸 회전한 뒤 다시 n칸씩 잘라 행으로 만든다
        # 시간 복잡도: O(m * n)
        n = len(grid[0])
        flat = [value for row in grid for value in row]
        k %= len(flat)
        flat = flat[-k:] + flat[:-k]
        return [flat[i : i + n] for i in range(0, len(flat), n)]
