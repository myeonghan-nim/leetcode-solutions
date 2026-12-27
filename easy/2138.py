class Solution:
    def divideString(self, s: str, k: int, fill: str) -> List[str]:
        # k글자씩 잘라 모으고, ljust로 마지막 묶음의 모자란 자리를 fill로 채운다
        # 시간 복잡도: O(n)
        return [s[i : i + k].ljust(k, fill) for i in range(0, len(s), k)]
