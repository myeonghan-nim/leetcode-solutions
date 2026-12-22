class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        # chars의 글자별 개수를 세어 두고, 단어에 필요한 글자 수가 모두 그 안에 들어가면 단어 길이를 더한다. L은 chars와 모든 단어의 글자 수 합이다
        # 시간 복잡도: O(L)
        available = Counter(chars)
        return sum(len(word) for word in words if Counter(word) <= available)
