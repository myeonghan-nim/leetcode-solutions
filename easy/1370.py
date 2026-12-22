class Solution:
    def sortString(self, s: str) -> str:
        # 글자별 개수를 세어 두고, 작은 글자부터 한 번, 큰 글자부터 한 번씩 남은 글자를 하나씩 꺼내기를 다 쓸 때까지 되풀이한다
        # 시간 복잡도: O(n)
        counts = Counter(s)
        letters = sorted(counts)
        result = []
        while len(result) < len(s):
            for char in letters + letters[::-1]:
                if counts[char]:
                    result.append(char)
                    counts[char] -= 1
        return "".join(result)
