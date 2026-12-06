class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # matched[i][j]를 s[i:]와 p[j:]의 일치 여부로 두고 뒤에서부터 채운다. 다음 글자가 '*'이면 현재 원소를 0번 쓰거나(j + 2), 첫 글자가 맞을 때 s만 한 글자 넘기고 같은 원소를 다시 쓴다(i + 1)
        # 시간 복잡도: O(m * n), m = len(s), n = len(p)
        m, n = len(s), len(p)
        matched = [[False] * (n + 1) for _ in range(m + 1)]
        matched[m][n] = True
        for i in range(m, -1, -1):  # i = m부터 도는 이유: 빈 문자열도 'a*b*' 같은 패턴과는 일치한다
            for j in range(n - 1, -1, -1):
                first_matches = i < m and p[j] in (s[i], '.')
                if j + 1 < n and p[j + 1] == '*':
                    matched[i][j] = matched[i][j + 2] or (first_matches and matched[i + 1][j])
                else:
                    matched[i][j] = first_matches and matched[i + 1][j + 1]
        return matched[0][0]
