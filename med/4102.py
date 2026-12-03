class Solution:
    def countValidSubstrings(self, s: str) -> int:
        # 끝을 고정하면, 그 끝까지 완성된 "abc" 중 가장 늦게 시작한 것의 시작 인덱스보다 뒤에서 시작하는 부분 문자열만 유효하다. 그 인덱스를 들고 한 번 훑으며 개수를 더한다
        # 시간 복잡도: O(n)
        abc_start = -1
        count = 0
        for end in range(len(s)):
            if end >= 2 and s[end - 2 : end + 1] == 'abc':
                abc_start = end - 2
            count += end - abc_start
        return count
