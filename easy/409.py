class Solution:
    def longestPalindrome(self, s: str) -> int:
        # 횟수가 홀수인 글자는 하나씩 남기고 나머지는 모두 짝지어 양쪽에 놓을 수 있다. 남은 글자 중 하나는 가운데에 둘 수 있으므로 1을 더한다
        # 시간 복잡도: O(n)
        odd = sum(count % 2 for count in Counter(s).values())
        return len(s) - odd + (odd > 0)
