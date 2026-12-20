class Solution:
    def numberOfLines(self, widths: List[int], s: str) -> List[int]:
        # 글자를 차례로 놓다가 이번 글자를 더하면 100픽셀을 넘을 때 새 줄로 넘긴다
        # 시간 복잡도: O(n)
        lines, width = 1, 0
        for char in s:
            char_width = widths[ord(char) - ord('a')]
            if width + char_width > 100:
                lines += 1
                width = 0
            width += char_width
        return [lines, width]
