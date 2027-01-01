class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # 앞에서부터 반대쪽 글자와 비교한다. 뒤쪽 절반은 앞쪽 절반과 같은 짝을 다시 보는 것이라 가운데까지만 확인한다
        # 시간 복잡도: O(n)
        for i in range((len(s) + 1) // 2):
            if s[i] == s[-1 - i]:
                return i
        return -1
