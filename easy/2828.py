class Solution:
    def isAcronym(self, words: List[str], s: str) -> bool:
        # 각 단어의 첫 글자를 이어 붙인 문자열이 s와 같은지 본다
        # 시간 복잡도: O(n)
        return "".join(word[0] for word in words) == s
