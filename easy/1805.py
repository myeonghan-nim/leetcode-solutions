class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        # 숫자가 아닌 글자를 공백으로 바꿔 숫자 덩어리로 나누고, 앞의 0을 떼어 낸 문자열을 집합에 모아 서로 다른 것의 수를 센다
        # 시간 복잡도: O(n)
        spaced = "".join(ch if ch.isdigit() else " " for ch in word)
        return len({chunk.lstrip("0") for chunk in spaced.split()})
