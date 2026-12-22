class Solution:
    def stringMatching(self, words: list[str]) -> list[str]:
        # 단어가 모두 다르므로, 단어마다 자기와 다른 단어 안에 통째로 들어 있는지 하나씩 확인한다. L은 단어의 최대 길이다
        # 시간 복잡도: O(n² * L)
        return [word for word in words if any(word in other for other in words if word != other)]
