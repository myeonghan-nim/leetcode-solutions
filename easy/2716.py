class Solution:
    def minimizedStringLength(self, s: str) -> int:
        # 같은 글자가 둘 이상이면 하나를 골라 이웃한 같은 글자를 지울 수 있으므로, 글자마다 하나씩만 남는다. 서로 다른 글자의 수가 답이다
        # 시간 복잡도: O(n)
        return len(set(s))
