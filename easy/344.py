class Solution:
    def reverseString(self, s: List[str]) -> None:
        # 양 끝에서 가운데로 다가오며 두 글자를 맞바꾸면 추가 메모리 없이 제자리에서 뒤집힌다
        # 시간 복잡도: O(n)
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
