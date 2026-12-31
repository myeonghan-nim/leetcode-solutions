class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        # 앞뒤 글자가 달라야 하므로 같은 글자가 이어진 묶음 전체를 골라야 한다. 묶음이 끝날 때마다 길이가 정확히 k인지 본다
        # 시간 복잡도: O(n)
        run = 0
        for i, char in enumerate(s):
            run += 1
            if i == len(s) - 1 or s[i + 1] != char:
                if run == k:
                    return True
                run = 0
        return False
