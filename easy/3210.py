class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        # 글자마다 k칸 뒤의 글자로 바꾸는 것은 문자열을 왼쪽으로 k칸 돌리는 것과 같다. n칸을 돌리면 제자리이므로 k는 n으로 나눈 나머지만 쓴다
        # 시간 복잡도: O(n)
        shift = k % len(s)
        return s[shift:] + s[:shift]
