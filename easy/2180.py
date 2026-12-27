class Solution:
    def countEven(self, num: int) -> int:
        # (0, 1), (2, 3)처럼 둘씩 묶으면 끝자리만 1 차이 나므로 묶음마다 자릿수 합이 짝수인 수가 하나씩이다. 0을 빼고 세면 num // 2개이고, num의 자릿수 합이 홀수일 때만 (num - 1) // 2개가 된다
        # 시간 복잡도: O(log num)
        digit_sum = sum(map(int, str(num)))
        return (num - digit_sum % 2) // 2
