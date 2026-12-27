class Solution:
    def calculateTax(self, brackets: List[List[int]], income: int) -> float:
        # 구간마다 직전 상한부터 이번 상한(소득이 더 작으면 소득)까지의 금액에 세율을 곱해 더하고, 소득이 직전 상한 이하면 멈춘다. 100으로 나누는 일은 마지막에 한 번만 한다
        # 시간 복잡도: O(n)
        tax = 0
        prev_upper = 0
        for upper, percent in brackets:
            if income <= prev_upper:
                break
            tax += (min(income, upper) - prev_upper) * percent
            prev_upper = upper
        return tax / 100
