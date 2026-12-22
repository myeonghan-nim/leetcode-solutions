class Solution:
    def reformat(self, s: str) -> str:
        # 글자와 숫자를 나눠 개수 차이가 2 이상이면 만들 수 없고, 아니면 많은 쪽을 짝수 자리에, 적은 쪽을 홀수 자리에 놓는다
        # 시간 복잡도: O(n)
        letters = [char for char in s if char.isalpha()]
        digits = [char for char in s if char.isdigit()]
        if abs(len(letters) - len(digits)) > 1:
            return ""
        longer, shorter = (letters, digits) if len(letters) >= len(digits) else (digits, letters)
        result = [""] * len(s)
        result[::2] = longer
        result[1::2] = shorter
        return "".join(result)
