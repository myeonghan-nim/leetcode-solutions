class Solution:
    def concatHex36(self, n: int) -> str:
        # 진법으로 나눈 나머지가 가장 낮은 자리의 숫자다. 몫이 0이 될 때까지 나머지를 모은 뒤 뒤집으면 그 진법의 표기가 된다
        # 시간 복잡도: O(log n)
        DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        def convert(number: int, base: int) -> str:
            converted = []
            while number:
                number, remainder = divmod(number, base)
                converted.append(DIGITS[remainder])
            return "".join(reversed(converted))

        return convert(n**2, 16) + convert(n**3, 36)
