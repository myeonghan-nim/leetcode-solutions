class Solution:
    def convertDateToBinary(self, date: str) -> str:
        # 날짜를 "-"로 나눠 연, 월, 일을 각각 이진수로 바꾼 뒤 다시 "-"로 잇는다
        # 시간 복잡도: O(1)
        return "-".join(f"{int(part):b}" for part in date.split("-"))
