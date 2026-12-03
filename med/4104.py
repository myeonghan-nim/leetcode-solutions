class Solution:
    def countValidSubstrings(self, s: str) -> int:
        # 끝을 고정하면 시작이 왼쪽으로 갈수록 "abc"가 생기기만 하므로, 부분 수열 "abc"를 포함하게 되는 가장 늦은 시작 인덱스만 알면 된다. 그보다 뒤에서 시작하는 부분 문자열이 모두 유효하다
        # 시간 복잡도: O(n)
        a_start = ab_start = abc_start = -1  # 지금까지의 글자로 만드는 부분 수열 "a", "ab", "abc" 각각의 가장 늦은 시작 인덱스
        count = 0
        for end, char in enumerate(s):
            if char == 'a':
                a_start = end
            elif char == 'b':
                ab_start = a_start
            else:
                abc_start = ab_start
            count += end - abc_start
        return count
