class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # 두 문자열의 글자별 개수가 모두 같으면 애너그램이다
        # 시간 복잡도: O(n)
        return Counter(s) == Counter(t)
