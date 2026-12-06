class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # 스택에 아직 짝을 못 찾은 괄호의 위치를 쌓는다. 맨 위는 항상 지금 이어지는 올바른 구간의 바로 앞 위치이므로, ')'가 짝을 찾을 때마다 (현재 위치 - 맨 위)가 그 자리에서 끝나는 올바른 구간의 길이다
        # 시간 복잡도: O(n)
        unmatched = [-1]  # 문자열 시작 바로 앞을 첫 경계로 둔다
        longest = 0
        for index, char in enumerate(s):
            if char == '(':
                unmatched.append(index)
                continue

            unmatched.pop()
            if unmatched:
                longest = max(longest, index - unmatched[-1])
            else:
                unmatched.append(index)  # 꺼낸 것이 경계였다면 이 ')'는 짝이 없으므로 새 경계가 된다
        return longest
