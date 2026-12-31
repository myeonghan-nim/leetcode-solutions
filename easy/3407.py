class Solution:
    def hasMatch(self, s: str, p: str) -> bool:
        # "*"의 앞부분을 s에서 가장 먼저 나오는 곳에 맞추면 뒤에 남는 문자열이 가장 길다. 그 남은 문자열에 "*"의 뒷부분이 있는지 본다
        # 시간 복잡도: O(n·m)
        prefix, suffix = p.split("*")
        start = s.find(prefix)
        return start != -1 and suffix in s[start + len(prefix) :]
