class Solution:
    def validPalindrome(self, s: str) -> bool:
        # 양 끝에서 좁혀 오다 처음 어긋나는 곳에서 왼쪽 글자나 오른쪽 글자 하나를 뺀 나머지가 회문인지 확인한다
        # 시간 복잡도: O(n)
        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                skip_left = s[left + 1 : right + 1]
                skip_right = s[left:right]
                return skip_left == skip_left[::-1] or skip_right == skip_right[::-1]
            left += 1
            right -= 1
        return True
