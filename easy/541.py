class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        # 2k 간격의 시작점마다 k글자 구간을 뒤집으며, 슬라이스가 문자열 끝에서 잘리므로 남은 글자가 k보다 적은 경우도 함께 처리된다
        # 시간 복잡도: O(n)
        chars = list(s)
        for start in range(0, len(chars), 2 * k):
            chars[start : start + k] = reversed(chars[start : start + k])
        return "".join(chars)
