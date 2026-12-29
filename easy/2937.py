class Solution:
    def findMinimumOperations(self, s1: str, s2: str, s3: str) -> int:
        # 뒤에서만 지울 수 있으므로 세 문자열에 남는 것은 공통 접두사다. 가장 긴 공통 접두사를 남기고 나머지 글자를 모두 지운다
        # 시간 복잡도: O(n)
        prefix = 0
        for char1, char2, char3 in zip(s1, s2, s3):
            if not char1 == char2 == char3:
                break
            prefix += 1
        if prefix == 0:
            return -1
        return len(s1) + len(s2) + len(s3) - 3 * prefix
