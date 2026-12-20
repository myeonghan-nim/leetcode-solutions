class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        # 양 끝에서 좁혀 오며 글자가 아닌 칸은 건너뛰고, 둘 다 글자이면 서로 바꾼다
        # 시간 복잡도: O(n)
        chars = list(s)
        left, right = 0, len(chars) - 1
        while left < right:
            if not chars[left].isalpha():
                left += 1
            elif not chars[right].isalpha():
                right -= 1
            else:
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1
        return ''.join(chars)
