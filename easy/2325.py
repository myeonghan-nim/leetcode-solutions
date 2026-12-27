class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        # key에서 처음 나오는 순서대로 글자에 a, b, c, ...를 짝지어 치환표를 만들고, message의 글자를 표대로 바꾼다. 공백은 자기 자신으로 바뀌도록 표에 미리 넣어 둔다
        # 시간 복잡도: O(n + m)
        table = {" ": " "}
        for char in key:
            if char not in table:
                # 표에 먼저 넣어 둔 공백 하나를 빼야 지금까지 짝지은 글자의 수가 된다
                table[char] = chr(ord("a") + len(table) - 1)
        return "".join(table[char] for char in message)
