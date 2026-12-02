class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        # 여는 괄호 수를 세다가 닫는 괄호가 오면 하나와 짝짓고, 짝지을 여는 괄호가 없으면 추가할 수로 센다. 끝까지 짝을 못 찾은 여는 괄호도 하나씩 추가해야 한다
        # 시간 복잡도: O(n)
        open_ = need = 0
        for c in s:
            if c == "(":
                open_ += 1
            elif open_:
                open_ -= 1
            else:
                need += 1
        return open_ + need
