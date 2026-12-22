class Solution:
    def reorderSpaces(self, text: str) -> str:
        # 공백 수를 단어 사이 칸 수로 나눠 고르게 넣고 나머지는 끝에 붙인다. 단어가 하나면 공백을 모두 끝에 붙인다
        # 시간 복잡도: O(n)
        words = text.split()
        spaces = text.count(" ")
        if len(words) == 1:
            return words[0] + " " * spaces
        gap, extra = divmod(spaces, len(words) - 1)
        return (" " * gap).join(words) + " " * extra
