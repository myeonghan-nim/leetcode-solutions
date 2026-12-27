class Solution:
    def minMaxDifference(self, num: int) -> int:
        # 앞자리일수록 값에 크게 영향을 주므로, 최댓값은 9가 아닌 첫 숫자를 모두 9로 바꿔 만들고 최솟값은 첫 숫자를 모두 0으로 바꿔 만든다
        # 시간 복잡도: O(log num)
        s = str(num)
        first_non_nine = next((digit for digit in s if digit != "9"), "9")
        largest = int(s.replace(first_non_nine, "9"))
        smallest = int(s.replace(s[0], "0"))
        return largest - smallest
