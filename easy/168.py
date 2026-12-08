class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        # 0이 없는 26진법이라, 매 자리마다 1을 빼서 0부터 25로 맞춘 뒤 나머지로 끝 글자를 구하고 몫으로 다음 자리를 계산한다
        # 시간 복잡도: O(log columnNumber)
        letters = []
        while columnNumber:
            columnNumber, remainder = divmod(columnNumber - 1, 26)
            letters.append(chr(ord('A') + remainder))
        return ''.join(reversed(letters))
