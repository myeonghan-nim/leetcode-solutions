class Solution:
    def digitSum(self, s: str, k: int) -> str:
        # 길이가 k 이하가 될 때까지, k글자씩 잘라 묶음마다 숫자의 합을 구하고 그 합들을 이어 붙이기를 되풀이한다
        # 시간 복잡도: O(n)
        while len(s) > k:
            s = "".join(str(sum(map(int, s[i : i + k]))) for i in range(0, len(s), k))
        return s
