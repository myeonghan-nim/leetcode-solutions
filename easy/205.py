class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # 일대일 대응이면 서로 다른 (s 문자, t 문자) 짝의 수가 s의 서로 다른 문자 수, t의 서로 다른 문자 수와 모두 같다
        # 시간 복잡도: O(n)
        return len(set(s)) == len(set(t)) == len(set(zip(s, t)))
