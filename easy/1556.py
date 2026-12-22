class Solution:
    def thousandSeparator(self, n: int) -> str:
        # 파이썬 서식으로 천 단위 쉼표를 붙인 뒤 쉼표를 마침표로 바꾼다
        # 시간 복잡도: O(log n)
        return f"{n:,}".replace(",", ".")
