class Solution:
    def reformatNumber(self, number: str) -> str:
        # 숫자만 남긴 뒤 3자리씩 끊되, 남은 숫자가 4자리 이하가 되면 멈춘다. 4자리가 남으면 한 자리 블록이 생기지 않도록 2자리씩 둘로 나눈다
        # 시간 복잡도: O(n)
        digits = number.replace(" ", "").replace("-", "")
        blocks = []
        i = 0
        while len(digits) - i > 4:
            blocks.append(digits[i : i + 3])
            i += 3
        rest = digits[i:]
        if len(rest) == 4:
            blocks += [rest[:2], rest[2:]]
        else:
            blocks.append(rest)
        return "-".join(blocks)
