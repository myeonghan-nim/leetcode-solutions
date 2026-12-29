class Solution:
    def splitWordsBySeparator(self, words: List[str], separator: str) -> List[str]:
        # 단어마다 split으로 나누고, 구분자가 맨 앞이나 맨 뒤에 있거나 이어져 있을 때 생기는 빈 문자열은 버린다. L은 모든 단어 길이의 합이다
        # 시간 복잡도: O(L)
        return [part for word in words for part in word.split(separator) if part]
