class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        # 길이가 같고, 글자 종류 수와 단어 종류 수와 (글자, 단어) 짝의 종류 수가 모두 같으면 일대일 대응이다
        # 시간 복잡도: O(n), n = s의 길이
        words = s.split()
        if len(pattern) != len(words):
            return False
        return len(set(pattern)) == len(set(words)) == len(set(zip(pattern, words)))
