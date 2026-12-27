class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        # 길이가 k인 부분 문자열을 차례로 수로 바꿔, 0이 아니면서 num을 나누어떨어지게 하는 것을 센다. d는 num의 자릿수다
        # 시간 복잡도: O(d * k)
        s = str(num)
        count = 0
        for i in range(len(s) - k + 1):
            divisor = int(s[i : i + k])
            if divisor and num % divisor == 0:
                count += 1
        return count
