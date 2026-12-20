class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        # 시작 칸의 원래 색과 같은 칸을 스택으로 따라가며 상하좌우로 번지듯 새 색으로 칠한다
        # 시간 복잡도: O(m * n)
        original = image[sr][sc]
        if original == color:  # 같은 색이면 칠해도 구분이 안 돼 같은 칸을 끝없이 다시 넣게 된다
            return image
        rows, cols = len(image), len(image[0])
        stack = [(sr, sc)]
        while stack:
            r, c = stack.pop()
            if 0 <= r < rows and 0 <= c < cols and image[r][c] == original:
                image[r][c] = color
                stack.extend(((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)))
        return image
