class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        # 왼쪽 글자부터 읽으며 지금까지의 값에 26을 곱하고, A를 1로 치는 현재 글자 값을 더한다
        # 시간 복잡도: O(n)
        number = 0
        for letter in columnTitle:
            number = number * 26 + ord(letter) - ord('A') + 1
        return number
