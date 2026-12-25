class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        # 문자열마다 나온 횟수를 세어 두고, 원래 순서대로 보면서 한 번만 나온 문자열을 세어 k번째를 돌려준다
        # 시간 복잡도: O(n)
        counts = Counter(arr)
        for word in arr:
            if counts[word] == 1:
                k -= 1
                if k == 0:
                    return word
        return ""
