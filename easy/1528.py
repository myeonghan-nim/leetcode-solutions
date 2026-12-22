class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        # i번째 글자를 indices[i] 자리에 놓는다
        # 시간 복잡도: O(n)
        result = [""] * len(s)
        for char, i in zip(s, indices):
            result[i] = char
        return "".join(result)
