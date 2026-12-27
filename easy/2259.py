class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        # 바로 뒤에 더 큰 숫자가 오는 digit을 지우면 그 자리의 값이 커지므로, 그런 첫 자리를 지운다. 그런 자리가 없으면 어디를 지워도 작아지므로 가장 뒤의 digit을 지워 손해를 줄인다
        # 시간 복잡도: O(n)
        last = -1
        for i, char in enumerate(number):
            if char == digit:
                last = i
                if i + 1 < len(number) and number[i + 1] > digit:
                    break
        return number[:last] + number[last + 1 :]
