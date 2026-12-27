class Solution:
    def vowelStrings(self, words: List[str], left: int, right: int) -> int:
        # left부터 right까지의 단어 중 첫 글자와 끝 글자가 모두 모음인 것을 센다
        # 시간 복잡도: O(right - left)
        return sum(word[0] in "aeiou" and word[-1] in "aeiou" for word in words[left : right + 1])
