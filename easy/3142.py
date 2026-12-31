class Solution:
    def satisfiesConditions(self, grid: List[List[int]]) -> bool:
        # 모든 열이 위아래로 같으려면 모든 행이 첫 행과 같아야 한다. 그러면 좌우가 다른지는 첫 행에서만 확인하면 된다
        # 시간 복잡도: O(m·n)
        first = grid[0]
        return all(row == first for row in grid) and all(left != right for left, right in zip(first, first[1:]))
