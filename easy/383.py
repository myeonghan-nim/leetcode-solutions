class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # Counter의 <= 비교는 모든 글자에서 왼쪽 개수가 오른쪽 개수 이하인지 확인하므로, 잡지의 글자 수가 편지에 필요한 만큼 있는지 한 번에 판별된다
        # 시간 복잡도: O(n + m)
        return Counter(ransomNote) <= Counter(magazine)
