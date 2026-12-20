class Solution:
    def defangIPaddr(self, address: str) -> str:
        # 모든 '.'을 '[.]'로 바꾼다
        # 시간 복잡도: O(n)
        return address.replace('.', '[.]')
