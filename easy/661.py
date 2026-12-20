class Solution:
    def imageSmoother(self, img: List[List[int]]) -> List[List[int]]:
        # 칸마다 격자 안에 있는 주변 3×3 칸의 합과 개수를 세어 내림한 평균을 구한다
        # 시간 복잡도: O(m * n)
        rows, cols = len(img), len(img[0])
        result = [[0] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                total = count = 0
                for nr in range(max(r - 1, 0), min(r + 2, rows)):
                    for nc in range(max(c - 1, 0), min(c + 2, cols)):
                        total += img[nr][nc]
                        count += 1
                result[r][c] = total // count
        return result
