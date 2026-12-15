class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # t를 한 번만 앞으로 훑는 반복자를 두고 s의 글자를 차례로 찾는다. in은 찾은 위치까지 반복자를 소비하므로, 다음 글자는 그 뒤에서만 찾게 되어 순서가 지켜진다
        # 시간 복잡도: O(n + m)
        remaining = iter(t)
        return all(ch in remaining for ch in s)
