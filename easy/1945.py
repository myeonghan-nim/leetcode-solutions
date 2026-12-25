class Solution:
    def getLucky(self, s: str, k: int) -> int:
        # 글자를 알파벳 순서 번호로 바꿔 이어 붙인 숫자 문자열을 만들고, 자릿수의 합으로 바꾸는 일을 k번 반복한다
        # 시간 복잡도: O(n + k)
        digits = "".join(str(ord(ch) - ord("a") + 1) for ch in s)
        for _ in range(k):
            digits = str(sum(map(int, digits)))
        return int(digits)
