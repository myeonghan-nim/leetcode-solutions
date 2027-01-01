class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
        # 0이 아닌 자릿수마다 성분이 하나씩 필요하다. 높은 자리부터 숫자에 그 자리의 10의 거듭제곱을 곱해 담으면 내림차순이 된다
        # 시간 복잡도: O(log n)
        digits = str(n)
        return [int(digit) * 10 ** (len(digits) - 1 - i) for i, digit in enumerate(digits) if digit != "0"]
