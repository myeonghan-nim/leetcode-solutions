class Solution:
    def digitCount(self, num: str) -> bool:
        # 숫자마다 나온 횟수를 세어 두고, 자리 i마다 숫자 i가 나온 횟수가 num[i]와 같은지 확인한다
        # 시간 복잡도: O(n)
        counts = Counter(num)
        return all(counts[str(i)] == int(digit) for i, digit in enumerate(num))
