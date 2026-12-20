class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        # typed를 한 글자씩 보며 name의 다음 글자와 같으면 함께 넘기고, 다르면 바로 앞 글자를 길게 누른 것이어야 한다
        # 시간 복잡도: O(n + m)
        i = 0
        for j, char in enumerate(typed):
            if i < len(name) and name[i] == char:
                i += 1
            elif j == 0 or char != typed[j - 1]:
                return False
        return i == len(name)
