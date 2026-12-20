class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        # 단어를 외계 알파벳 순위의 리스트로 바꾸면 리스트 비교가 사전 순 비교가 되므로, 이웃한 단어끼리 순서를 확인한다. L은 단어 길이의 합이다
        # 시간 복잡도: O(L)
        rank = {char: index for index, char in enumerate(order)}
        keys = [[rank[char] for char in word] for word in words]
        return all(a <= b for a, b in zip(keys, keys[1:]))
