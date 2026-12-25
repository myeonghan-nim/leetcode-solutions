class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        # 단어 길이를 차례로 더하다가 s의 길이에 닿거나 넘는 순간에만 판단한다. 길이가 정확히 같고 그때까지의 단어를 이어 붙인 것이 s와 같아야 한다
        # 시간 복잡도: O(n)
        prefix_length = 0
        for i, word in enumerate(words):
            prefix_length += len(word)
            if prefix_length >= len(s):
                return prefix_length == len(s) and "".join(words[: i + 1]) == s
        return False
