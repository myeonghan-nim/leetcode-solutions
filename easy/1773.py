class Solution:
    def countMatches(self, items: List[List[str]], ruleKey: str, ruleValue: str) -> int:
        # ruleKey를 물건 정보 안의 자리(type 0, color 1, name 2)로 바꾼 뒤, 그 자리의 값이 ruleValue와 같은 물건을 센다
        # 시간 복잡도: O(n)
        field = ("type", "color", "name").index(ruleKey)
        return sum(item[field] == ruleValue for item in items)
