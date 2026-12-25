class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        # 글자는 어디로든 옮길 수 있으므로, 전체에서 글자마다 나온 횟수가 단어 수로 나누어떨어지면 똑같이 나눠 줄 수 있다. S는 모든 단어 길이의 합이다
        # 시간 복잡도: O(S)
        counts = Counter("".join(words))
        return all(count % len(words) == 0 for count in counts.values())
