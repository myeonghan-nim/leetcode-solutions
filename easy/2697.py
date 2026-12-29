class Solution:
    def makeSmallestPalindrome(self, s: str) -> str:
        # 마주 보는 두 글자가 다르면 한 번은 바꿔야 하므로, 둘 중 사전순으로 앞선 글자에 맞추면 횟수도 가장 적고 결과도 가장 앞선다
        # 시간 복잡도: O(n)
        chars = list(s)
        for i in range(len(chars) // 2):
            chars[i] = chars[-1 - i] = min(chars[i], chars[-1 - i])
        return "".join(chars)
