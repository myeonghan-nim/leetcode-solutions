class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        # 길이, 네 종류의 글자가 하나 이상씩 있는지, 이웃한 두 글자가 같은 곳이 없는지를 차례로 확인한다
        # 시간 복잡도: O(n)
        return (
            len(password) >= 8
            and any(char.islower() for char in password)
            and any(char.isupper() for char in password)
            and any(char.isdigit() for char in password)
            and any(char in "!@#$%^&*()-+" for char in password)
            and all(a != b for a, b in zip(password, password[1:]))
        )
