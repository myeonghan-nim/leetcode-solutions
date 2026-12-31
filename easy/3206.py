class Solution:
    def numberOfAlternatingGroups(self, colors: List[int]) -> int:
        # 연속한 세 타일에서 가운데가 양옆과 모두 다른 곳을 센다. 음수 인덱스가 배열 끝을 가리키므로 원형도 그대로 처리된다
        # 시간 복잡도: O(n)
        return sum(colors[i - 2] != colors[i - 1] != colors[i] for i in range(len(colors)))
