class Solution:
    def findWords(self, words: List[str]) -> List[str]:
        # 소문자로 바꾼 단어의 글자 집합이 어느 한 줄의 글자 집합에 포함되면 그 줄만으로 칠 수 있다. S는 모든 단어 길이의 합이다
        # 시간 복잡도: O(S)
        rows = [set("qwertyuiop"), set("asdfghjkl"), set("zxcvbnm")]
        return [word for word in words if any(set(word.lower()) <= row for row in rows)]
