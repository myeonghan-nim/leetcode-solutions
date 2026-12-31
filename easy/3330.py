class Solution:
    def possibleStringCount(self, word: str) -> int:
        # 길게 누른 적이 없는 경우가 하나 있고, 같은 글자가 이어진 묶음은 길이보다 하나 적은 만큼 줄일 수 있다. 이는 앞 글자와 같은 자리의 개수와 같다
        # 시간 복잡도: O(n)
        return 1 + sum(left == right for left, right in zip(word, word[1:]))
