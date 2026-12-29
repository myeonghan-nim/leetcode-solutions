class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        # 홀수가 되려면 맨 끝이 1이어야 하므로 1 하나를 끝에 두고, 나머지 1은 모두 앞쪽에 몰아 값을 가장 크게 만든다
        # 시간 복잡도: O(n)
        ones = s.count("1")
        return "1" * (ones - 1) + "0" * (len(s) - ones) + "1"
