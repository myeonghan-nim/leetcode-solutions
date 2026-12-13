class Solution:
    def reverseVowels(self, s: str) -> str:
        # 양 끝에서 각자 다음 모음까지 건너뛴 뒤 두 모음을 맞바꾸고, 두 포인터가 만날 때까지 반복한다
        # 시간 복잡도: O(n)
        vowels = set('aeiouAEIOU')
        chars = list(s)
        left, right = 0, len(chars) - 1
        while left < right:
            if chars[left] not in vowels:
                left += 1
            elif chars[right] not in vowels:
                right -= 1
            else:
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1
        return ''.join(chars)
