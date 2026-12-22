class Solution:
    def freqAlphabets(self, s: str) -> str:
        # 뒤에서부터 읽어 '#'을 만나면 그 앞의 두 자리를, 아니면 한 자리를 글자로 바꾼다
        # 시간 복잡도: O(n)
        result = []
        i = len(s) - 1
        while i >= 0:
            if s[i] == "#":
                code = int(s[i - 2 : i])
                i -= 3
            else:
                code = int(s[i])
                i -= 1
            result.append(chr(ord("a") + code - 1))
        return "".join(reversed(result))
