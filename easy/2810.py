class Solution:
    def finalString(self, s: str) -> str:
        # 실제로 뒤집는 대신 뒤집힌 상태인지만 기억하고, 뒤집힌 상태에서는 글자를 덱의 앞에 붙인다. 끝났을 때 뒤집힌 상태면 한 번만 거꾸로 읽는다
        # 시간 복잡도: O(n)
        chars = deque()
        is_reversed = False
        for char in s:
            if char == "i":
                is_reversed = not is_reversed
            elif is_reversed:
                chars.appendleft(char)
            else:
                chars.append(char)
        return "".join(reversed(chars) if is_reversed else chars)
