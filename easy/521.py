class Solution:
    def findLUSlength(self, a: str, b: str) -> int:
        # 두 문자열이 다르면 더 긴 쪽(길이가 같으면 아무 쪽) 전체가 다른 쪽의 부분 수열이 될 수 없고, 같으면 모든 부분 수열이 공통이다
        # 시간 복잡도: O(n)
        return -1 if a == b else max(len(a), len(b))
