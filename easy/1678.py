class Solution:
    def interpret(self, command: str) -> str:
        # "G"는 그대로 두고 "()"는 "o"로, "(al)"은 "al"로 바꾼다
        # 시간 복잡도: O(n)
        return command.replace("()", "o").replace("(al)", "al")
