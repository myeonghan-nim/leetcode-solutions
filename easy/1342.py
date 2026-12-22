class Solution:
    def numberOfSteps(self, num: int) -> int:
        # 짝수면 반으로 나누고 홀수면 1을 빼기를 0이 될 때까지 되풀이하며 횟수를 센다
        # 시간 복잡도: O(log num)
        steps = 0
        while num:
            num = num // 2 if num % 2 == 0 else num - 1
            steps += 1
        return steps
