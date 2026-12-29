class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        # 집합으로 두 번 나온 수를 찾고, 1부터 n²까지의 합에서 그 수를 한 번만 넣은 실제 합을 빼 빠진 수를 구한다
        # 시간 복잡도: O(n²)
        size = len(grid) ** 2
        seen = set()
        total = repeated = 0
        for row in grid:
            for value in row:
                if value in seen:
                    repeated = value
                else:
                    seen.add(value)
                    total += value
        return [repeated, size * (size + 1) // 2 - total]
