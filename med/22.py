class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # 한 글자씩 붙여 나가는 백트래킹이다. '('는 n개를 다 쓰기 전까지, ')'는 아직 닫히지 않은 '('가 있을 때만 붙이면 올바른 문자열만 만들어진다. 결과 개수가 카탈란 수이고 문자열 하나의 길이가 2n이라서 이 복잡도가 나온다
        # 시간 복잡도: O(4^n / sqrt(n))
        result = []

        def build(prefix: str, opened: int, closed: int) -> None:
            if closed == n:
                result.append(prefix)
                return
            if opened < n:
                build(prefix + '(', opened + 1, closed)
            if closed < opened:
                build(prefix + ')', opened, closed + 1)

        build('', 0, 0)
        return result
