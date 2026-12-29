class Solution:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        # 연속한 0의 개수와 그 뒤를 잇는 1의 개수를 세면, 둘 중 작은 쪽의 두 배가 그 자리에서 끝나는 균형 부분 문자열의 길이다
        # 시간 복잡도: O(n)
        longest = zeros = ones = 0
        for char in s:
            if char == "0":
                # 1 다음에 0이 나오면 새 묶음이 시작된다
                if ones:
                    zeros = ones = 0
                zeros += 1
            else:
                ones += 1
                longest = max(longest, 2 * min(zeros, ones))
        return longest
